#!/bin/bash
# save audit state to branch audit-progress of the repo
T=$(cat /home/sandbox/.vault/github-token-2ddc96/password); U="https://x-access-token:$T@github.com/mahmoud01090723076-max/tablawi-tajweed-64.git"
rm -rf /tmp/snap; mkdir /tmp/snap; cd /tmp/snap; git init -q -b audit-progress
cp -r /tmp/work/prog /tmp/work/*.py /tmp/work/q*.json /tmp/work/snap.sh /tmp/snap/ 2>/dev/null
[ -f /tmp/work/NOTES.md ] && cp /tmp/work/NOTES.md .
git add -A; git -c user.name=tablawi-bot -c user.email=bot@users.noreply.github.com commit -q -m "audit progress 040-056"
timeout 60 git push -q -f "$U" HEAD:refs/heads/audit-progress 2>&1 | sed "s/$T/…/g" | tail -1; echo snap done
