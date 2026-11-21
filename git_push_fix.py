import subprocess

p1 = subprocess.run(['git', 'add', '-A'], cwd=r'D:\mindtrap_ai-main', capture_output=True, text=True)
p2 = subprocess.run(['git', 'commit', '-m', 'Fix answer text truncation: allow multi-line auto-wrapping and natural expansion'], cwd=r'D:\mindtrap_ai-main', capture_output=True, text=True)
p3 = subprocess.run(['git', 'push', 'origin', 'main'], cwd=r'D:\mindtrap_ai-main', capture_output=True, text=True)

print("Commit:", p2.stdout)
print("Push:", p3.stdout, p3.stderr)
