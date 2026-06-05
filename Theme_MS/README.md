# Difficulty Theme Generator

This is a beginner-friendly Python Flask microservice that returns a battle theme based on a selected difficulty.

## Setup

Install the required package:

```bash
pip install -r requirements.txt
```

## Run

Start the service:

```bash
python app.py
```

The service runs on:

```text
http://localhost:5001
```

## Endpoint

### POST `/theme`

Send JSON with one field:

```json
{
  "difficulty": "easy"
}
```

Valid difficulty values are:

- `easy`
- `normal`
- `hard`

## Test With Curl

Easy:

```bash
curl -X POST http://localhost:5001/theme -H "Content-Type: application/json" -d "{\"difficulty\":\"easy\"}"
```

Normal:

```bash
curl -X POST http://localhost:5001/theme -H "Content-Type: application/json" -d "{\"difficulty\":\"normal\"}"
```

Hard:

```bash
curl -X POST http://localhost:5001/theme -H "Content-Type: application/json" -d "{\"difficulty\":\"hard\"}"
```

Invalid difficulty example:

```bash
curl -X POST http://localhost:5001/theme -H "Content-Type: application/json" -d "{\"difficulty\":\"expert\"}"
```

Missing difficulty example:

```bash
curl -X POST http://localhost:5001/theme -H "Content-Type: application/json" -d "{}"
```

## Test With Thunder Client

You can also test this service using the Thunder Client extension in VS Code.

### Easy Theme

1. Open Thunder Client.
2. Click **New Request**.
3. Set the method to **POST**.
4. Enter this URL:

```text
http://localhost:5001/theme
```

5. Go to the **Body** tab.
6. Select **JSON**.
7. Enter this JSON:

```json
{
  "difficulty": "easy"
}
```

8. Click **Send**.

You should get a response like:

```json
{
  "description": "A beginner-friendly battle with low enemy damage.",
  "difficulty": "easy",
  "enemy_damage": 10,
  "enemy_hp": 80,
  "theme": "Color in Training"
}
```

### Normal Theme

Use the same POST request URL, but change the body to:

```json
{
  "difficulty": "normal"
}
```

### Hard Theme

Use the same POST request URL, but change the body to:

```json
{
  "difficulty": "hard"
}
```

### Invalid Request Test

To test the error response, send:

```json
{
  "difficulty": "expert"
}
```

You should receive a `400` status code with an error message.
