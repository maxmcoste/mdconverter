function initEditor(fileId, filename) {
    const editor = new EasyMDE({
        element: document.getElementById("markdown-editor"),
        spellChecker: false,
        autosave: { enabled: false },
        toolbar: [
            "bold", "italic", "heading", "|",
            "quote", "unordered-list", "ordered-list", "|",
            "link", "image", "|",
            "preview", "side-by-side", "fullscreen", "|", "guide"
        ],
        sideBySideFullscreen: false,
        status: ["lines", "words"],
    });

    // Download via server (preserves edited content)
    document.getElementById("download-btn").addEventListener("click", function () {
        document.getElementById("download-content").value = editor.value();
        document.getElementById("download-form").submit();
    });

    // Copy to clipboard
    document.getElementById("copy-btn").addEventListener("click", function () {
        const btn = this;
        navigator.clipboard.writeText(editor.value()).then(function () {
            btn.textContent = "Copied!";
            setTimeout(function () {
                btn.textContent = "Copy";
            }, 2000);
        });
    });
}
