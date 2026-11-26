async function saveNote() {
    const noteInput = document.getElementById("noteInput");
    const note = noteInput.value.trim();

    if (note === "") {
        alert("Please write a note!");
        return;
    }

    try {
        const response = await fetch("/add_note", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ note: note })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error);
            return;
        }

        alert(result.message);
        noteInput.value = "";
        loadNotes();

    } catch (error) {
        alert("Unable to save note!");
    }
}

async function loadNotes() {
    const response = await fetch("/get_notes");
    const notes = await response.json();

    const notesList = document.getElementById("notesList");
    notesList.innerHTML = "";

    notes.forEach(function(note) {
        const div = document.createElement("div");
        div.className = "note";
        div.textContent = note.content;
        notesList.appendChild(div);
    });
}

loadNotes();