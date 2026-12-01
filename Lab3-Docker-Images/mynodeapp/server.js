const express = require("express");
const app = express();

const PORT = process.env.PORT || 3001;
const VERSION = process.env.APP_VERSION || "2.0";
const APP_NAME = process.env.APP_NAME || "My Node.js App";

app.get("/", (req, res) => {
    res.send(`
        <h1>Hello from my custom Node.js Docker image!</h1>
        <h2>Version ${VERSION}</h2>
        <p>Application: ${APP_NAME}</p>
        <p>Port: ${PORT}</p>
    `);
});

app.get("/about", (req, res) => {
    res.send(`
        <h2>This is a simple Express app running in Docker</h2>
        <p>Updated version: ${VERSION}</p>
    `);
});

app.listen(PORT, "0.0.0.0", () => {
    console.log(`Server is running on port ${PORT}`);
    console.log(`Application version: ${VERSION}`);
});
