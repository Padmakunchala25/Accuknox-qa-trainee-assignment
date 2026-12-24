#!/usr/bin/env bash

while IFS= read -r line; do
    [[ -z "$line" || "$line" == $'\r' ]] && break
done

message=$(fortune | cowsay)
body="<pre>${message}</pre>"

printf 'HTTP/1.1 200 OK\r\n'
printf 'Content-Type: text/html; charset=utf-8\r\n'
printf 'Content-Length: %s\r\n' "${#body}"
printf 'Connection: close\r\n'
printf '\r\n'
printf '%s' "$body"
