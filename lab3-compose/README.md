# Lab 3: DevOps Passport 🛂

A small web app with two containers: **web** (Flask) and **redis** (database).
One command starts both. You install nothing: no Python, no Redis.

## Before you start
Free port 5000 from Lab 2:
```bash
docker rm -f app1
```

## Run it
```bash
cd lab3-compose
docker compose up -d
docker compose ps
```
Open port **5000** from the **Ports** tab, fill in the form and get your passport.

## Explore (do these in order)

1. **Find the container.** The page footer shows a container ID. Run `docker ps` and find it.
2. **Peek at the logs.** `docker compose logs web`
3. **Restart test.** Run `docker compose down`, then `docker compose up -d`. Is your passport still there? Why?
4. **Delete the data.** Run `docker compose down -v`, then `up -d` again. What changed? What does `-v` remove?
5. **Look inside the compose file.** Where is the name `redis` defined? How does the app find it?

## Challenge: add a field
Edit `templates/index.html` and `app.py` to add a new question (e.g. "Favorite programming language").
Rebuild with:
```bash
docker compose up -d --build
```

## Clean up
```bash
docker compose down -v
```
