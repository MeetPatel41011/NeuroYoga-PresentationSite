import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

old_node = """const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
  return (
    <div className="relative flex flex-col items-center z-20">
      <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10 mb-4">
        <div className="w-full flex flex-col gap-3">"""

new_node = """const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
  return (
    <div className="relative flex flex-col items-center z-20">
      <div className="flex flex-col items-center w-56 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-4 rounded-[1.5rem] shadow-2xl relative z-10 mb-4">
        <div className="w-full flex flex-col gap-2">"""

content = content.replace(old_node, new_node)

old_text = """      {/* Floating Explanatory Text with Arrow */}
      <div className="absolute left-full top-1/2 -translate-y-[50%] ml-2 w-[400px] hidden xl:flex items-center gap-2 pointer-events-none">
        <SketchyArrow className="w-[180px] h-auto shrink-0 invert brightness-200 opacity-80" />
        <p className="text-[12px] text-slate-300 font-medium leading-relaxed italic">
          Specify constraints here. The system autonomously fuses real-time smartwatch biometrics and executes the complete Dual-Encoder pipeline locally on the edge—ensuring zero latency and total data privacy.
        </p>
      </div>"""

new_text = """      {/* Floating Explanatory Text with Arrow */}
      <div className="absolute left-full top-1/2 -translate-y-[50%] ml-2 w-[400px] hidden xl:flex flex-col items-start pointer-events-none">
        <p className="text-[11px] text-slate-300 font-medium leading-relaxed italic ml-[130px] mb-[-15px] max-w-[270px]">
          Specify constraints here. The system autonomously fuses real-time smartwatch biometrics and executes the complete Dual-Encoder pipeline locally on the edge—ensuring zero latency and total data privacy.
        </p>
        <SketchyArrow className="w-[180px] h-auto shrink-0 invert brightness-200 opacity-80" />
      </div>"""

content = content.replace(old_text, new_text)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated Card Size and Text position!")