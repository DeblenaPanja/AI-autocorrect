const textInput = document.getElementById('text-input');
const statusText = document.getElementById('status-text');

let typingTimer;
const doneTypingInterval = 1500; // 1.5 seconds

// Listen for every keystroke
textInput.addEventListener('input', () => {
    // Clear the timer if the user keeps typing
    clearTimeout(typingTimer);
    
    // Update the UI
    statusText.textContent = "Typing...";
    statusText.style.color = "#f39c12"; // Orange

    if (textInput.value.trim() !== '') {
        // If they stop typing for 1.5 seconds, run the AI function
        typingTimer = setTimeout(autoCorrectText, doneTypingInterval);
    } else {
        statusText.textContent = "Ready";
        statusText.style.color = "#888"; // Gray
    }
});

async function autoCorrectText() {
    const originalText = textInput.value.trim();
    if (!originalText) return;

    statusText.textContent = "Auto-correcting...";
    statusText.style.color = "#3498db"; // Blue

    try {
        const response = await fetch('http://127.0.0.1:5000/correct', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: originalText })
        });

        const data = await response.json();

        // If the AI successfully corrected it
        if (data.corrected_text && !data.corrected_text.startsWith("Error:")) {
            // Only replace the text if the AI actually made a change
            if (originalText !== data.corrected_text) {
                textInput.value = data.corrected_text;
            }
            statusText.textContent = "Fixed! ✨";
            statusText.style.color = "#2ecc71"; // Green
        } else {
            statusText.textContent = "No corrections needed.";
            statusText.style.color = "#888";
        }
    } catch (error) {
        console.error("Error:", error);
        statusText.textContent = "Server disconnected.";
        statusText.style.color = "#e74c3c"; // Red
    }

    // Reset the status text back to "Ready" after 3 seconds
    setTimeout(() => {
        if (statusText.textContent === "Fixed! ✨" || statusText.textContent === "No corrections needed.") {
            statusText.textContent = "Ready";
            statusText.style.color = "#888";
        }
    }, 3000);
}
