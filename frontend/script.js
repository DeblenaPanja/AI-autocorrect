const inputArea = document.getElementById('user-input');
const correctBtn = document.getElementById('correct-btn');
const outputBox = document.getElementById('output-box');

if (inputArea && correctBtn && outputBox) {
    const setOutput = (message, isEmpty = false) => {
        outputBox.textContent = message;
        outputBox.classList.toggle('empty-state', isEmpty);
    };

    correctBtn.addEventListener('click', async () => {
        const textToFix = inputArea.value;

        if (!textToFix.trim()) {
            setOutput('Please type something first!', true);
            return;
        }

        setOutput('✨ AI is thinking...');
        correctBtn.disabled = true;
        correctBtn.textContent = 'Correcting...';

        try {
            const response = await fetch('/correct', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text: textToFix })
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const data = await response.json();
            setOutput(data.corrected_text || 'No correction returned.', false);
        } catch (error) {
            console.error('Connection Error:', error);
            setOutput('⚠️ Oops! Could not connect to the AI server. Make sure Python is running.', false);
        } finally {
            correctBtn.disabled = false;
            correctBtn.textContent = 'Correct Text ✨';
        }
    });
}