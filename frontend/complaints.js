const token = localStorage.getItem("token");

let currentUser;
let role;





if (!token) {
  window.location.href = "login.html";
}




async function getCurrentUser() {

  const response = await fetch(
    "http://127.0.0.1:8000/me",
    {
      headers: {
        "Authorization": `Bearer ${token}`
      }
    }
  );

  const data = await response.json();

  if (!response.ok) {

    localStorage.removeItem("token");

    window.location.href = "login.html";

    return;
  }

  currentUser = data.username;

  role = data.role;

  document.getElementById("welcome").innerText =
    `Welcome ${currentUser}`;
}




document.getElementById("logoutBtn").addEventListener("click", () => {
  localStorage.removeItem("token");

  window.location.href = "login.html";
});





const form = document.getElementById("complaintForm");
const complaint_form_section = document.getElementsByClassName("complaint-form-section")[0];





form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;
  const room = document.getElementById("room").value;
  const student = currentUser;

  const response = await fetch("http://127.0.0.1:8000/complaints", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    },
    body: JSON.stringify({
      title,
      description,
      room,
      student,
    }),
  });

  const data = await response.json();

  if (!response.ok) {
    alert(data.detail);
    return;
  }

  await loadComplaints();
  form.reset();
});

async function loadComplaints() {
  const response = await fetch("http://127.0.0.1:8000/complaints");

  if (!response.ok) {
    console.error("Failed to fetch complaints");
    return;
  }

  const complaints = await response.json();

  const container = document.getElementById("complaints");

  container.innerHTML = "";

  if (role === "student") {
    const myComplaints = complaints.filter(
      (complaint) => complaint.student === currentUser,
    );

    myComplaints.forEach((complaint) => {
      container.innerHTML += `
      <div class="complaint">
          <h3>${complaint.title}</h3>

          <p>${complaint.description}</p>

          <p><strong>Room:</strong> ${complaint.room}</p>

          <p><strong>Student:</strong> ${complaint.student}</p>

          <p>
              <strong>Status:</strong>
              ${complaint.resolved ? "Resolved ✅" : "Pending ⏳"}
          </p>
          
          <button onclick="deleteComplaint(${complaint.id})" class="deleteBtn">
            Delete
          </button>
      </div>
    `;
    });
  }

  if (role === "warden") {
    complaint_form_section.style.display = "none";
    complaints.forEach((complaint) => {
      container.innerHTML += `
      <div class="complaint">
          <h3>${complaint.title}</h3>

          <p>${complaint.description}</p>

          <p><strong>Room:</strong> ${complaint.room}</p>

          <p><strong>Student:</strong> ${complaint.student}</p>

          <p>
              <strong>Status:</strong>
              ${complaint.resolved ? "Resolved ✅" : "Pending ⏳"}
          </p>
          
          ${
            !complaint.resolved
              ? `
              <button onclick="deleteComplaint(${complaint.id})" class="deleteBtn">
            Delete
          </button>
      <button onclick="resolveComplaint(${complaint.id})" class="resolveBtn">
          Resolve
      </button>
    `
              : `<button onclick="deleteComplaint(${complaint.id})" class="deleteBtn">
            Delete
          </button>`
          }
      </div>
    `;
    });
  }
}

async function resolveComplaint(id) {
  const response = await fetch(`http://127.0.0.1:8000/complaints/${id}`, {
    method: "PATCH",
    headers: {
      "Authorization": `Bearer ${token}`
    }
  });

  const data = await response.json();

  if (!response.ok) {
    alert(data.detail);
    return;
  }

  await loadComplaints();
}

async function deleteComplaint(id) {
  const confirmed = confirm(
    "Are you sure you want to delete this complaint?"
  );

  if (!confirmed) return;

  const response = await fetch(
    `http://127.0.0.1:8000/complaints/${id}`,
    {
      method: "DELETE",
      headers: {
        "Authorization": `Bearer ${token}`
      }
    }
  );

  const data = await response.json();

  if (!response.ok) {

    alert(data.detail);

    return;
  }

  await loadComplaints();

}

(async () => {

  await getCurrentUser();

  await loadComplaints();

})();