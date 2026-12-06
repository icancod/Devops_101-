# Docker Cheat Sheet

## Images
| Command | What it does |
|---|---|
| `docker pull <image>` | Download an image |
| `docker images` | List local images |
| `docker build -t <name> .` | Build an image from the Dockerfile in this folder |
| `docker rmi <image>` | Delete an image |

## Containers
| Command | What it does |
|---|---|
| `docker run <image>` | Create and start a container |
| `docker run -d <image>` | ...in the background |
| `docker run -p 8080:80 <image>` | Map your port 8080 to container port 80 |
| `docker run --name <n> <image>` | Give it a name |
| `docker ps` | Running containers |
| `docker ps -a` | All containers, including stopped |
| `docker logs <name>` | View output |
| `docker exec -it <name> bash` | Open a shell inside |
| `docker stop <name>` | Stop |
| `docker rm <name>` | Remove a stopped container |
| `docker rm -f <name>` | Stop and remove |

## Compose
| Command | What it does |
|---|---|
| `docker compose up -d` | Build and start everything |
| `docker compose ps` | Status of services |
| `docker compose logs` | Combined logs |
| `docker compose down` | Stop and remove everything |

## Dockerfile keywords
| Keyword | Meaning |
|---|---|
| `FROM` | Starting image |
| `WORKDIR` | Folder inside the container |
| `COPY` | Copy files in |
| `RUN` | Run a command while **building** |
| `EXPOSE` | Document the port the app uses |
| `CMD` | Command to run when the container **starts** |

## Port mapping
`-p 8080:80` = `your port : container port`

## Cleanup everything
```bash
docker rm -f $(docker ps -aq)
```
