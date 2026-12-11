
const input = document.getElementById("inputText");
const output = document.getElementById("output");

const translateButton = document.getElementById("translateButton");
const buttonText = document.getElementById("buttonText");
const clearButton = document.getElementById("clearButton");
const copyButton = document.getElementById("copyButton");

const characterCount = document.getElementById("characterCount");
const outputStatus = document.getElementById("outputStatus");
const cellCount = document.getElementById("cellCount");

let brailleText = "";

input.addEventListener("input", () => {
    const count = input.value.length;
    characterCount.textContent = `${count} ${count === 1 ? "character" : "characters"}`;
});

async function translateText() {
    const text = input.value;

    if (!text.trim()) {
        output.replaceChildren();
        output.textContent = "Please enter some text first.";
        outputStatus.textContent = "Input required";
        return;
    }

    translateButton.disabled = true;
    buttonText.textContent = "Translating...";
    outputStatus.textContent = "Processing";
    copyButton.disabled = true;

    try {
        const response = await fetch("/api/translate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Translation failed.");
        }

        renderBraille(data.cells);

        brailleText = data.cells.map(cell => {
            if (cell === null) return " ";

            const pattern = cell.reduce(
                (value, dot, index) => value | (dot << index),
                0
            );

            return String.fromCodePoint(0x2800 + pattern);
        }).join("");

        cellCount.textContent =
            `${data.cell_count} ${data.cell_count === 1 ? "cell" : "cells"}`;

        outputStatus.textContent = "Translation complete";
        copyButton.disabled = data.cell_count === 0;

    } catch (error) {
        output.replaceChildren();
        output.textContent = error.message;
        outputStatus.textContent = "Translation failed";
        cellCount.textContent = "0 cells";
        brailleText = "";

    } finally {
        translateButton.disabled = false;
        buttonText.textContent = "Translate to Braille";
    }
}

function renderBraille(cells) {
    const fragment = document.createDocumentFragment();

    cells.forEach(cell => {
        if (cell === null) {
            const space = document.createElement("span");
            space.className = "word-space";
            space.setAttribute("aria-hidden", "true");
            fragment.appendChild(space);
            return;
        }

        const activeDots = cell
            .map((dot, index) => dot ? index + 1 : null)
            .filter(dot => dot !== null);

        const brailleCell = document.createElement("span");
        brailleCell.className = "braille-cell";
        brailleCell.setAttribute(
            "aria-label",
            activeDots.length
                ? `Braille cell, dots ${activeDots.join(", ")}`
                : "Empty Braille cell"
        );

        cell.forEach(dot => {
            const circle = document.createElement("span");
            circle.className = dot ? "braille-dot active" : "braille-dot";
            circle.setAttribute("aria-hidden", "true");
            brailleCell.appendChild(circle);
        });

        fragment.appendChild(brailleCell);
    });

    output.replaceChildren(fragment);
}

translateButton.addEventListener("click", translateText);

clearButton.addEventListener("click", () => {
    input.value = "";
    output.innerHTML = '<p class="empty-state">Your Braille cells will appear here.</p>';

    characterCount.textContent = "0 characters";
    outputStatus.textContent = "Waiting for input";
    cellCount.textContent = "0 cells";

    brailleText = "";
    copyButton.disabled = true;
    input.focus();
});

copyButton.addEventListener("click", async () => {
    try {
        await navigator.clipboard.writeText(brailleText);
        copyButton.textContent = "Copied!";
    } catch {
        copyButton.textContent = "Copy unavailable";
    }
});

input.addEventListener("keydown", event => {
    if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
        translateText();
    }
});
