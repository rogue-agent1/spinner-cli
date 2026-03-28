#!/usr/bin/env python3
"""spinner_cli - CLI spinner/loading indicator that wraps a command."""
import sys, subprocess, threading, time, itertools

SPINNERS = {
    'dots': ['⠋','⠙','⠹','⠸','⠼','⠴','⠦','⠧','⠇','⠏'],
    'line': ['-','\\','|','/'],
    'circle': ['◐','◓','◑','◒'],
    'arrow': ['←','↖','↑','↗','→','↘','↓','↙'],
    'moon': ['🌑','🌒','🌓','🌔','🌕','🌖','🌗','🌘'],
    'clock': ['🕐','🕑','🕒','🕓','🕔','🕕','🕖','🕗','🕘','🕙','🕚','🕛'],
    'bounce': ['⠁','⠂','⠄','⡀','⢀','⠠','⠐','⠈'],
}

def spin(label, style='dots', stop_event=None):
    frames = itertools.cycle(SPINNERS.get(style, SPINNERS['dots']))
    while not stop_event.is_set():
        sys.stderr.write(f'\r{next(frames)} {label}')
        sys.stderr.flush()
        time.sleep(0.1)
    sys.stderr.write('\r' + ' ' * (len(label) + 4) + '\r')

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: spinner_cli.py [-s STYLE] [-m MSG] -- COMMAND\nStyles: " + ', '.join(SPINNERS)); return
    style = args[args.index('-s')+1] if '-s' in args else 'dots'
    msg = args[args.index('-m')+1] if '-m' in args else 'Working...'
    if '--demo' in args:
        for name in SPINNERS:
            stop = threading.Event()
            t = threading.Thread(target=spin, args=(name, name, stop), daemon=True)
            t.start(); time.sleep(2); stop.set(); t.join()
        return
    cmd_start = args.index('--') + 1 if '--' in args else 0
    cmd = ' '.join(args[cmd_start:])
    if not cmd: print("No command given"); return
    stop = threading.Event()
    t = threading.Thread(target=spin, args=(msg, style, stop), daemon=True)
    t.start()
    rc = subprocess.call(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    stop.set(); t.join()
    print(f"{'✅' if rc==0 else '❌'} {msg} (exit {rc})")
    sys.exit(rc)

if __name__ == '__main__': main()
