# Challenges (pick one, or do all)

## 1. Change and rebuild
Go to `lab2-build`, change the message in `app.py`, rebuild, and confirm the page updates.

## 2. Scale it
Run **three** containers of `my-first-app` on ports 5000, 5001 and 5002. Check them in the Ports tab.

## 3. Break it and fix it 🔧
The folder `broken/` contains an app that will not build or run. There are **three bugs**.
```bash
cd challenges/broken
docker build -t broken-app .
docker run -d -p 5000:5000 broken-app
```
Read the error messages carefully. They tell you what is wrong.
Success = the page says "You fixed it!"

## 4. Extend the passport
In `lab3-compose`, add a new field to the form and show it on the welcome page. See that lab's README.
