# Lab 3: Two services, one command

A Flask web app that counts visits using a Redis database. Two containers, one file.

```bash
cd lab3-compose
docker compose up -d
docker compose ps
```
Open port 5000, refresh a few times and watch the counter go up.

```bash
docker compose logs
docker compose down
```

**Think about it:** in `app.py` the app connects to the host called `redis`. Where is that name defined?
