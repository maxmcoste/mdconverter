# MD Converter

A simple application that converts Word (.docx) and PDF files into Markdown (.md) format. Upload your file, edit the result in a live editor, and download the final Markdown.

---

## What you need before starting

- **Python 3.9 or newer** must be installed on your computer.
  - **Mac**: Open the Terminal app and type `python3 --version`. If you see a version number, you're good. If not, download Python from [python.org/downloads](https://www.python.org/downloads/) and run the installer.
  - **Windows**: Open the Start menu, search for "cmd", open it, and type `python --version`. If you see a version number, you're good. If not, download Python from [python.org/downloads](https://www.python.org/downloads/), run the installer, and **make sure to check the box that says "Add Python to PATH"** during installation.

---

## How to download the application

1. Go to the project page on GitHub.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Find the downloaded ZIP file (usually in your Downloads folder) and unzip it.
5. You should now have a folder called `mdconverter`.

---

## How to run the application

### On Mac

1. Open the `mdconverter` folder in Finder.
2. Double-click the file called **`start.command`**.
3. If you see a popup saying the file "can't be opened because it is from an unidentified developer":
   - Go to **System Settings > Privacy & Security**.
   - Scroll down and click **Open Anyway** next to the message about `start.command`.
   - Alternatively, right-click the file, select **Open**, and click **Open** in the dialog.
4. A Terminal window will appear. The first time you run it, it will set things up automatically (this may take a minute or two).
5. Your web browser will open automatically with the application ready to use.
6. **Keep the Terminal window open** while you use the app. To stop the app, close the Terminal window or press `Ctrl + C` in it.

### On Windows

1. Open the `mdconverter` folder in File Explorer.
2. Double-click the file called **`start.bat`**.
3. A command prompt window will appear. The first time you run it, it will set things up automatically (this may take a minute or two).
4. Your web browser will open automatically with the application ready to use.
5. **Keep the command prompt window open** while you use the app. To stop the app, close the window or press `Ctrl + C` in it.

---

## How to use the application

1. **Upload a file** -- Drag and drop a `.docx` or `.pdf` file onto the upload area, or click to browse your files. Then click **Convert to Markdown**.
2. **Edit the result** -- The converted Markdown appears in an editor. You can make changes directly. Use the toolbar buttons for formatting (bold, italic, headings, lists, etc.). Click the eye icon in the toolbar to preview how it looks.
3. **Download** -- When you're happy with the result, click **Download .md** to save the file. You can also click **Copy** to copy the text to your clipboard.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| "Python is not installed" error | Install Python from [python.org/downloads](https://www.python.org/downloads/). On Windows, make sure to check "Add Python to PATH" during installation. |
| Browser doesn't open automatically | Open your browser manually and go to `http://localhost:8080`. |
| Page won't load / "connection refused" | Make sure the Terminal / command prompt window is still open and running. Try launching again. |
| "Permission denied" on Mac | Right-click `start.command`, select **Open**, then click **Open** in the dialog. |
| Conversion looks wrong | PDF conversion depends on the file's structure. Scanned PDFs (images of text) won't convert well. Word documents generally give the best results. |
| App won't start, port already in use | The app will automatically try the next available port. Check the Terminal output for the correct address. |
