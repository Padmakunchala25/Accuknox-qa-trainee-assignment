#!/usr/bin/env bash

SRVPORT=4499

prerequisites() {
    command -v cowsay >/dev/null 2>&1 &&
    command -v fortune >/dev/null 2>&1 &&
    command -v socat >/dev/null 2>&1 || {
        echo "Install prerequisites."
        exit 1
    }
}

main() {
    prerequisites
    echo "Wisecow HTTPS served on port=$SRVPORT..."
    exec socat OPENSSL-LISTEN:$SRVPORT,cert=/tls/tls.crt,key=/tls/tls.key,verify=0,reuseaddr,fork EXEC:"/app/handle_request.sh"
}

main

