# Linux Basics: Essential Terminal Commands

## 1. Navigation & File Management

| Command | Description | Example |
| :--- | :--- | :--- |
| `pwd` | Print the current working directory | `pwd` |
| `ls -la` | List all files and folders (including hidden ones) | `ls -la` |
| `cd` | Change directory | `cd linux-basics` |
| `mkdir` | Create a new folder | `mkdir projects` |
| `touch` | Create a new empty file | `touch notes.txt` |
| `cp` | Copy a file or folder | `cp file1.txt backup.txt` |
| `mv` | Move or rename a file | `mv old.txt new.txt` |
| `rm` | Delete a file (`rm -r` for a folder) | `rm notes.txt` |

---

## 2. Viewing & Searching Files

```bash
cat file.txt            # Display the full content of a file
head -n 5 file.txt      # Show the first 5 lines of a file
tail -n 5 file.txt      # Show the last 5 lines of a file
grep "error" log.txt    # Search for a specific word inside a file
```

---

## 3. Permissions & System Info

```bash
chmod +x script.sh      # Make a script file executable
sudo apt update         # Update package list (Debian/Ubuntu)
whoami                  # Show current logged-in username
clear                   # Clear the terminal screen
```

---

## 4. Linux Networking Commands (CCNA Link)

```bash
ip a                    # Display network interfaces and IP addresses
ping -c 4 8.8.8.8       # Send 4 test packets to check internet connectivity
traceroute google.com   # Trace the path packets take to a destination
ss -tuln                # Show active listening ports
```
