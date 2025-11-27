import subprocess

def ping_target(target):
    print(f"\nRunning ping test for {target}...\n")
    try:
        result = subprocess.run(["ping", "-n", "5", target], capture_output=True, text=True)
        output = result.stdout
        print(output)

        if "Lost = 0" in output:
            print("\nStatus: Stable ✓")
        else:
            print("\nStatus: Packet Loss Detected ⚠️")

    except Exception as e:
        print("Error:", e)
