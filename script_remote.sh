#!/usr/bin/env bash
set -euo pipefail

# Replace with your actual Linode public IP
LINODE_IP="172.235.18.72"
S=http://$LINODE_IP:8000/mcp
ACCEPT='application/json, text/event-stream'
CT='application/json'

echo "Testing MCP server at: $S"
echo "---"

curl -sS \
  -H "Accept: $ACCEPT" \
  -H "Content-Type: $CT" \
  -X POST "$S" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{
        "name":"add",
        "arguments":{"a":25,"b":3}
      }}'
echo
