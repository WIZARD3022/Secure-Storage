
#!/bin/bash
DIR=/secure/files
inotifywait -m -e modify,create $DIR | while read path action file; do
    python3 crypto/encrypt_file.py "$path/$file"
    python3 scripts/register_file.py "$path/$file"
done
