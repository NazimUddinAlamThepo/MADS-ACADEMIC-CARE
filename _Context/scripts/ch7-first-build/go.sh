W=$(cygpath -w "$PWD"); powershell -ExecutionPolicy Bypass -File ep.ps1 "$W\\$1.docx" "$W\\$1.pdf" && python sp.py $1.pdf $2
