# Lab 2: Build your own image

Files here: `app.py` (a tiny web app), `requirements.txt`, `Dockerfile`.

```bash
cd lab2-build
docker build -t my-first-app .
docker run -d --name app1 -p 5000:5000 my-first-app
```
Open port 5000 from the **Ports** tab.

**Read the Dockerfile line by line.** Can you explain each one?

**Now change something:** edit the message in `app.py`, then rebuild and rerun:
```bash
docker rm -f app1
docker build -t my-first-app .
docker run -d --name app1 -p 5000:5000 my-first-app
```
Notice the second build is much faster. Why? (Hint: layers and caching.)

When you finish, free the port for the next lab:
```bash
docker rm -f app1
```
