# Palette Save Service

This is a beginner-friendly Python Flask microservice that saves color palettes to a local JSON file so players can save palettes they thought were nice to use.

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
http://localhost:5002
```

## Endpoints

### POST `/save-palette`

Saves a palette.

Send JSON with:

```json
{
  "name": "Sunset",
  "colors": ["#FF5733", "#FFC300", "#900C3F"]
}
```

Test with curl:

```bash
curl -X POST http://localhost:5002/save-palette -H "Content-Type: application/json" -d "{\"name\":\"Sunset\",\"colors\":[\"#FF5733\",\"#FFC300\",\"#900C3F\"]}"
```

Invalid example:

```bash
curl -X POST http://localhost:5002/save-palette -H "Content-Type: application/json" -d "{\"name\":\"\",\"colors\":[]}"
```

### GET `/palettes`

Returns all saved palettes.

Test with curl:

```bash
curl http://localhost:5002/palettes
```

## Test With Thunder Client

You can also test this service using the Thunder Client extension in VS Code.

### Save a Palette

1. Open Thunder Client.
2. Click **New Request**.
3. Set the method to **POST**.
4. Enter this URL:

```text
http://localhost:5002/save-palette
```

5. Go to the **Body** tab.
6. Select **JSON**.
7. Enter this JSON:

```json
{
  "name": "Sunset",
  "colors": ["#FF5733", "#FFC300", "#900C3F"]
}
```

8. Click **Send**.

You should get a response like:

```json
{
  "message": "Palette saved successfully.",
  "palette": {
    "colors": ["#FF5733", "#FFC300", "#900C3F"],
    "name": "Sunset"
  }
}
```

### View Saved Palettes

1. Click **New Request**.
2. Set the method to **GET**.
3. Enter this URL:

```text
http://localhost:5002/palettes
```

4. Click **Send**.

You should see all palettes saved in `saved_palettes.json`.

### Invalid Request Test

To test the error response, create a POST request to:

```text
http://localhost:5002/save-palette
```

Use this JSON body:

```json
{
  "name": "",
  "colors": []
}
```

You should receive a `400` status code with an error message.
