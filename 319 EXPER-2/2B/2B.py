Part 1: Process Monitoring and Job Control
ps
ps -f
top


Press q to exit top.
sleep 120 &
jobpid=$!
ps -p "$jobpid"
jobs -l
fg


Press Ctrl + Z to suspend the foreground process.
jobs
bg
jobs
kill "$jobpid"
wait "$jobpid"
jobs


Part 2: Shell Script – Automatic File Backup
Step 1: Create directory and files
mkdir -p ~/os-lab/s2/script-lab
cd ~/os-lab/s2/script-lab

touch a.txt b.txt
nano backup.sh


Step 2: Enter this Python-free Bash script
#!/usr/bin/env bash
set -u

mkdir -p backup || exit 1
count=0

for file in *.txt; do
    [ -f "$file" ] || continue

    if [ -e "backup/$file" ]; then
        printf 'Skipped: %s (exists)\n' "$file"
    elif cp -- "$file" backup/; then
        printf 'Copied: %s\n' "$file"
        count=$((count + 1))
    else
        printf 'Copy failed: %s\n' "$file" >&2
        exit 1
    fi
done

printf 'Files copied: %d\n' "$count"


Save using Ctrl + O, press Enter, then Ctrl + X.

Step 3: Give execute permission
chmod u+x backup.sh


Step 4: Run the script
./backup.sh


Step 5: Check backup files
ls backup


Step 6: Run the script again
./backup.sh