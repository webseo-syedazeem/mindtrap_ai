import subprocess

p = subprocess.run("git add prepare_mindtrap_zip.py", cwd=r"D:\mindtrap_ai-main", shell=True, capture_output=True, text=True)
p2 = subprocess.run(['git', 'commit', '-m', 'Add MindTrap release packaging script'], cwd=r"D:\mindtrap_ai-main", capture_output=True, text=True)
p3 = subprocess.run("git push origin main", cwd=r"D:\mindtrap_ai-main", shell=True, capture_output=True, text=True)

print("Commit output:", p2.stdout)
print("Push output:", p3.stdout, p3.stderr)
