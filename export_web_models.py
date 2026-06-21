import torch
import torch.nn as nn
import json
import numpy as np
import shutil
import os

# Recreate the exact User Tower structure
class UserTower(nn.Module):
    def __init__(self, user_input_dim=17, embed_dim=32):
        super(UserTower, self).__init__()
        self.user_tower = nn.Sequential(
            nn.Linear(user_input_dim, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, embed_dim)
        )
        
    def forward(self, user_features):
        return self.user_tower(user_features)

print("Loading PyTorch User Tower weights...")
model = UserTower()
# The notebook saved `model.user_tower.state_dict()`.
try:
    state_dict = torch.load('output/output_files/two_tower_user.pth', map_location=torch.device('cpu'), weights_only=True)
except TypeError:
    state_dict = torch.load('output/output_files/two_tower_user.pth', map_location=torch.device('cpu'))


# Adjust keys if necessary
if list(state_dict.keys())[0].startswith('user_tower.'):
    new_state_dict = {}
    for k, v in state_dict.items():
        new_state_dict[k.replace('user_tower.', '')] = v
    state_dict = new_state_dict

# It might also have keys like '0.weight', '0.bias' which map perfectly to nn.Sequential
model.user_tower.load_state_dict(state_dict)
model.eval()

print("Exporting to ONNX...")
os.makedirs('public', exist_ok=True)
dummy_input = torch.randn(1, 17, requires_grad=True)
torch.onnx.export(model, dummy_input, "public/user_tower.onnx",
                  export_params=True,
                  opset_version=14,
                  do_constant_folding=True,
                  input_names=['user_features'],
                  output_names=['user_embedding'],
                  dynamic_axes={'user_features': {0: 'batch_size'},
                                'user_embedding': {0: 'batch_size'}})
print("Successfully exported public/user_tower.onnx")

print("Calculating StandardScaler parameters from synthetic data...")
with open('output/output_files/synthetic_user_data.json', 'r') as f:
    data = json.load(f)

sleep_hours = np.array([u['inputs']['sleep_hours'] for u in data])
noise_levels = np.array([u['inputs']['noise_level'] for u in data])

scaler_params = {
    "sleep": {
        "mean": float(np.mean(sleep_hours)),
        "scale": float(np.std(sleep_hours, ddof=0)) # StandardScaler uses population standard deviation (ddof=0)
    },
    "noise": {
        "mean": float(np.mean(noise_levels)),
        "scale": float(np.std(noise_levels, ddof=0))
    }
}

with open('public/scaler_params.json', 'w') as f:
    json.dump(scaler_params, f, indent=4)
print("Successfully exported public/scaler_params.json")

print("Copying pose_vectors.json to public folder...")
shutil.copy('output/output_files/pose_vectors.json', 'public/pose_vectors.json')
print("Successfully copied public/pose_vectors.json")
