const { app, BrowserWindow, Menu, ipcMain, shell, dialog } = require('electron');
const path = require('path');
const { spawn } = require('child_process');
const fs = require('fs');
const os = require('os');

// Keep a global reference of the window object
let mainWindow;
let pythonProcess = null;

function createWindow() {
  // Create the browser window
  mainWindow = new BrowserWindow({
    width: 1400,
    height: 900,
    minWidth: 1200,
    minHeight: 800,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      enableRemoteModule: false,
      preload: path.join(__dirname, 'preload.js')
    },
    icon: path.join(__dirname, '../assets/icon.png'),
    titleBarStyle: 'default',
    show: false,
    backgroundColor: '#0f172a'
  });

  // Load the app
  const isDev = process.env.NODE_ENV === 'development';
  if (isDev) {
    mainWindow.loadURL('http://localhost:3000');
    mainWindow.webContents.openDevTools();
  } else {
    mainWindow.loadFile(path.join(__dirname, '../build/index.html'));
  }

  // Show window when ready
  mainWindow.once('ready-to-show', () => {
    mainWindow.show();
    
    // Check if Python backend is available
    checkPythonBackend();
  });

  // Handle window closed
  mainWindow.on('closed', () => {
    mainWindow = null;
    if (pythonProcess) {
      pythonProcess.kill();
    }
  });

  // Handle external links
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    shell.openExternal(url);
    return { action: 'deny' };
  });
}

function checkPythonBackend() {
  const pythonPath = getPythonPath();
  if (pythonPath) {
    startPythonBackend(pythonPath);
  } else {
    console.log('Python not found, running in frontend-only mode');
  }
}

function getPythonPath() {
  const pythonCommands = ['python3', 'python', 'py'];
  for (const cmd of pythonCommands) {
    try {
      const result = require('child_process').execSync(`${cmd} --version`, { encoding: 'utf8' });
      if (result.includes('Python')) {
        return cmd;
    }
    } catch (error) {
      continue;
    }
  }
  return null;
}

function startPythonBackend(pythonPath) {
  const backendScript = path.join(__dirname, '../src/backend_server.py');
  
  if (fs.existsSync(backendScript)) {
    pythonProcess = spawn(pythonPath, [backendScript], {
      stdio: ['pipe', 'pipe', 'pipe']
    });

    pythonProcess.stdout.on('data', (data) => {
      console.log('Python Backend:', data.toString());
    });

    pythonProcess.stderr.on('data', (data) => {
      console.error('Python Backend Error:', data.toString());
    });

    pythonProcess.on('close', (code) => {
      console.log(`Python Backend exited with code ${code}`);
    });
  }
}

// Create menu template
const template = [
  {
    label: 'File',
    submenu: [
      {
        label: 'New Scan',
        accelerator: 'CmdOrCtrl+N',
        click: () => {
          mainWindow.webContents.send('menu-action', 'new-scan');
        }
      },
      {
        label: 'Open Configuration',
        accelerator: 'CmdOrCtrl+O',
        click: () => {
          mainWindow.webContents.send('menu-action', 'open-config');
        }
      },
      { type: 'separator' },
      {
        label: 'Exit',
        accelerator: process.platform === 'darwin' ? 'Cmd+Q' : 'Ctrl+Q',
        click: () => {
          app.quit();
        }
      }
    ]
  },
  {
    label: 'View',
    submenu: [
      { role: 'reload' },
      { role: 'forceReload' },
      { role: 'toggleDevTools' },
      { type: 'separator' },
      { role: 'resetZoom' },
      { role: 'zoomIn' },
      { role: 'zoomOut' },
      { type: 'separator' },
      { role: 'togglefullscreen' }
    ]
  },
  {
    label: 'Tools',
    submenu: [
      {
        label: 'Network Scanner',
        click: () => {
          mainWindow.webContents.send('menu-action', 'network-scanner');
        }
      },
      {
        label: 'Router Control',
        click: () => {
          mainWindow.webContents.send('menu-action', 'router-control');
        }
      },
      {
        label: 'Security Analysis',
        click: () => {
          mainWindow.webContents.send('menu-action', 'security-analysis');
        }
      }
    ]
  },
  {
    label: 'Help',
    submenu: [
      {
        label: 'About Shabakawy',
        click: () => {
          dialog.showMessageBox(mainWindow, {
            type: 'info',
            title: 'About Shabakawy',
            message: 'Shabakawy Enhanced v3.0.0',
            detail: 'Professional Network Security Monitor\n\nشبكتك في الحفظ والصون\nYour Network in Safety and Protection',
            buttons: ['OK']
          });
        }
      },
      {
        label: 'Documentation',
        click: () => {
          shell.openExternal('https://github.com/ssttrrss/shabakawyv1');
        }
      }
    ]
  }
];

// IPC handlers for Python backend communication
ipcMain.handle('get-system-info', async () => {
  return {
    platform: os.platform(),
    arch: os.arch(),
    hostname: os.hostname(),
    userInfo: os.userInfo(),
    totalMemory: os.totalmem(),
    freeMemory: os.freemem(),
    cpus: os.cpus().length
  };
});

ipcMain.handle('start-network-scan', async (event, options) => {
  if (pythonProcess) {
    // Send scan request to Python backend
    return { success: true, message: 'Scan started' };
  }
  return { success: false, message: 'Python backend not available' };
});

ipcMain.handle('get-network-interfaces', async () => {
  try {
    const { networkInterfaces } = require('os');
    return networkInterfaces();
  } catch (error) {
    return { error: error.message };
  }
});

// App event handlers
app.whenReady().then(() => {
  createWindow();
  
  // Create menu
  const menu = Menu.buildFromTemplate(template);
  Menu.setApplicationMenu(menu);
  
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) {
      createWindow();
    }
  });
});

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    app.quit();
  }
});

app.on('before-quit', () => {
  if (pythonProcess) {
    pythonProcess.kill();
  }
});

// Security: Prevent new window creation
app.on('web-contents-created', (event, contents) => {
  contents.on('new-window', (event, navigationUrl) => {
    event.preventDefault();
    shell.openExternal(navigationUrl);
  });
});
