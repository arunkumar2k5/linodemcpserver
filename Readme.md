# MCP Streamable HTTP Demo

Simple MCP server with stateless HTTP transport demonstrating remote server access.

## Files

- **`server.py`** - MCP server with `add` tool (binds to `0.0.0.0:8000`)
- **`client.py`** - Local client (connects to `localhost`)
- **`client_remote.py`** - Remote client (connects to Linode server)
- **`script_stateless.sh`** - Local bash test script
- **`script_stateful.sh`** - Stateful session bash test script
- **`script_remote.sh`** - Remote bash test script

## Requirements

```bash
pip install mcp==1.20.0
```

## Usage

### Run Server (on Linode)
```bash
python server.py
```

### Test Locally
```bash
python client.py
bash script_stateless.sh
```

### Test Remotely
**⚠️ Important:** Update the Linode IP address in:
- `client_remote.py` (line 8): `LINODE_IP = "YOUR_IP_HERE"`
- `script_remote.sh` (line 5): `LINODE_IP="YOUR_IP_HERE"`

Then run:
```bash
python client_remote.py
bash script_remote.sh
```

## Security Note

This is a **development setup only**. For production:
- Add HTTPS/SSL
- Implement authentication
- Add rate limiting
- Configure firewall rules
