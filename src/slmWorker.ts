import { pipeline, env } from '@xenova/transformers';

// Skip local check since we fetch from HF Hub
env.allowLocalModels = false;

class PipelineSingleton {
    static task: any = 'text2text-generation';
    static model = 'Xenova/LaMini-Flan-T5-77M';
    static instance: any = null;

    static async getInstance(progress_callback: any = null) {
        if (this.instance === null) {
            this.instance = await pipeline(this.task, this.model, { progress_callback });
        }
        return this.instance;
    }
}

self.addEventListener('message', async (event) => {
    const { text, type } = event.data;

    if (type === 'generate') {
        const generator = await PipelineSingleton.getInstance((x: any) => {
            self.postMessage({ status: 'progress', progress: x });
        });

        const result = await generator(text, {
            max_new_tokens: 64,
            temperature: 0.7,
            repetition_penalty: 1.2
        });

        self.postMessage({ status: 'complete', result: result[0].generated_text });
    }
});