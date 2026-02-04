import subprocess
import os
import time
import signal
import sys
import webbrowser
from threading import Timer


def start_server(directory, port):
    """Start HTTP server for a specific directory and port"""
    print(f"Starting server for {directory} on port {port}...")

    # Change to the directory and start server
    process = subprocess.Popen(
        ['python', '-m', 'http.server', str(port)],
        cwd=directory,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    return process


def open_browsers(ports, delay=3):
    """Open browsers after a delay"""

    def open_all():
        for port in ports:
            webbrowser.open(f'http://localhost:{port}')

    Timer(delay, open_all).start()


def main():
    # Define your HTML app directories and ports
    apps = [
        {'directory': './production_baseline', 'port': 3333, 'name': 'Golden App 1'},
        {'directory': './staging', 'port': 3331, 'name': 'Golden App 2'},
        {'directory': './development', 'port': 3332, 'name': 'Golden App 3'}
    ]

    processes = []

    try:
        # Start all servers
        for app in apps:
            if not os.path.exists(app['directory']):
                print(f"Warning: Directory {app['directory']} does not exist!")
                continue

            process = start_server(app['directory'], app['port'])
            processes.append(process)
            time.sleep(1)  # Small delay between starts

        print("\n" + "=" * 60)
        print("All HTML applications started successfully!")
        print("=" * 60)
        for app in apps:
            if os.path.exists(app['directory']):
                print(f"{app['name']:<15} -> http://localhost:{app['port']}")
        print("=" * 60)
        print("Opening browsers in 3 seconds...")
        print("Press Ctrl+C to stop all servers")

        # Auto-open browsers
        ports = [app['port'] for app in apps if os.path.exists(app['directory'])]
        open_browsers(ports)

        # Keep script running
        while True:
            # Check if any process died
            for i, process in enumerate(processes):
                if process.poll() is not None:
                    print(f"Server on port {apps[i]['port']} stopped unexpectedly")
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping all servers...")
        for process in processes:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        print("All servers stopped.")
        sys.exit(0)


if __name__ == "__main__":
    print("HTML Multi-App Launcher")
    print("Make sure your directory structure looks like:")
    print("├── launcher.py")
    print("├── app1/")
    print("│   └── index.html")
    print("├── app2/")
    print("│   └── index.html")
    print("└── app3/")
    print("    └── index.html")
    print()

    main()