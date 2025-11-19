const { app, BrowserWindow } = require('electron');
const path = require('path');
const fs = require('fs');

function createWindow() {
  // --- Read dynamic port from config.json ---
  let port = 8501; // default fallback

  try {
    const configPath = path.join(__dirname, "config.json");
    const raw = fs.readFileSync(configPath);
    const parsed = JSON.parse(raw);

    if (parsed.port) {
      port = parsed.port;
    }
  } catch (err) {
    console.log("⚠ Could not read config.json, using default port 8501");
  }

  // --- Create Main Window ---
  const win = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true
    }
  });

  const targetURL = `http://localhost:${port}`;
  console.log("🔗 Loading Streamlit from:", targetURL);

  win.loadURL(targetURL);

  // Optional: remove menu bar
  win.setMenuBarVisibility(false);
}

app.whenReady().then(() => {
  createWindow();

  app.on("activate", function () {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on("window-all-closed", function () {
  if (process.platform !== "darwin") app.quit();
});
