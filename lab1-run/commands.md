# Lab 1: Run existing containers

Goal: run a web server without installing it.

```bash
# 1. Download an image
docker pull nginx

# 2. List images on your machine
docker images

# 3. Start a container (background, port 8080 -> 80)
docker run -d --name mysite -p 8080:80 nginx

# 4. See running containers
docker ps

# 5. Open it: Ports tab -> 8080 -> globe icon

# 6. Read its logs (refresh the page, then run again)
docker logs mysite

# 7. Step inside the container (your prompt changes to root@...)
docker exec -it mysite bash
# now type these two lines ONE AT A TIME:
ls /usr/share/nginx/html
exit

# 8. Stop and remove it
docker stop mysite
docker rm mysite
```

**Try in the Containers panel (box icon in the left sidebar):** start another container, right-click it, and use *View Logs*, *Attach Shell* and *Stop*.

**Think about it:** you never installed nginx. Where did it come from?
