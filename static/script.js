async function loadNotes() {
    const response = await fetch("/get_notes");
    const notes = await response.json();

    const notesList = document.getElementById("notesList");
    notesList.innerHTML = "";

    notes.forEach(note => {
        const div = document.createElement("div");
        div.className = "note";

        const content = document.createElement("p");
        content.textContent = note.content;

        const editBtn = document.createElement("button");
        editBtn.textContent = "Edit";
        editBtn.onclick = () => editNote(note.id, note.content);

        const deleteBtn = document.createElement("button");
        deleteBtn.textContent = "Delete";
        deleteBtn.onclick = () => deleteNote(note.id);

        div.appendChild(content);
        div.appendChild(editBtn);
        div.appendChild(deleteBtn);

        notesList.appendChild(div);
    });
}

async function saveNote() {
    const input = document.getElementById("noteInput");
    const note = input.value.trim();

    if (!note) {
        alert("Please write a note!");
        return;
    }

    const response = await fetch("/add_note", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ note: note })
    });

    if (response.ok) {
        input.value = "";
        loadNotes();
    } else {
        alert("Unable to save note");
    }
}

async function editNote(id, oldContent) {
    const newContent = prompt("Edit your note:", oldContent);

    if (newContent === null || !newContent.trim()) return;

    const response = await fetch(`/edit_note/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ note: newContent })
    });

    if (response.ok) {
        loadNotes();
    } else {
        alert("Unable to edit note");
    }
}

async function deleteNote(id) {
    if (!confirm("Are you sure you want to delete this note?")) return;

    const response = await fetch(`/delete_note/${id}`, {
        method: "DELETE"
    });

    if (response.ok) {
        loadNotes();
    } else {
        alert("Unable to delete note");
    }
}

document.addEventListener("DOMContentLoaded", loadNotes);