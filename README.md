# DevOps 101: Docker Workshop 🐳

Hands-on labs for our DevOps + Docker peer session. Nothing to install: everything runs in your browser.

## Setup (2 minutes)

1. You need a **personal** GitHub account (free). Company-managed accounts won't work with Codespaces.
2. Click the button below, then **Create new codespace**.

   [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/icancod/Devops_101-)

3. Wait for VS Code to load in your browser (1-3 minutes).
4. Open the terminal: **Ctrl + `** (backtick) or *Terminal → New Terminal*.
5. Check it works:
   ```bash
   docker --version
   ```
6. Click the **Containers icon** (a small box) in the left sidebar. That is your Docker dashboard, like Docker Desktop. Ignore the optional extras like *Connect Registry* and *Install Docker DX*.

## Labs

| Lab | Folder | What you'll do |
|---|---|---|
| 1 | `lab1-run/` | Run ready-made containers |
| 2 | `lab2-build/` | Build your own image |
| 3 | `lab3-compose/` | Run the DevOps Passport app: web + database together |
| Challenge | `challenges/` | Fix it, change it, scale it |

Commands for every lab are in [`cheatsheet.md`](cheatsheet.md).

## Opening your running app

When a container listens on a port, Codespaces shows a popup: click **Open in Browser**.
Missed it? Open the **Ports** tab (bottom panel) and click the 🌐 globe icon next to the port.
Do **not** type `localhost` into your own browser; use the forwarded link.

## Golden rules

- **Paste one command at a time** and wait for the prompt to come back before the next one.
- If VS Code asks you to **rebuild the container**, click **Ignore**. A rebuild is slow and deletes your running containers.
- A **`favicon.ico` 404** error in the nginx logs is harmless. Ignore it.

## Stuck?

- **"port is already allocated"** → use a different left-side number, e.g. `-p 8081:80`
- **"Cannot connect to the Docker daemon"** → wait a minute and retry, or ask for help
- **Paste not working in terminal** → try Ctrl + Shift + V
- **`pip install` times out during a build** → tell the instructor. Do not wait it out.
- **Port busy between labs** → `docker rm -f $(docker ps -aq)` removes all containers
- Errors are the lesson. Read the last 3 lines of the error first.

## When you're done

Delete your codespace at [github.com/codespaces](https://github.com/codespaces) so it doesn't use your free quota.
