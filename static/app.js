const API_URL = "/api/posts";

document.addEventListener("DOMContentLoaded", () => {
  const postTableBody = document.querySelector("#postTable tbody");
  const postForm = document.querySelector("#postForm");

  // Load posts
  async function loadPosts() {
    const res = await fetch(API_URL);
    const posts = await res.json();
    postTableBody.innerHTML = "";
    posts.forEach(post => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${post.id}</td>
        <td>${post.title}</td>
        <td>${post.content}</td>
        <td>${post.author}</td>
        <td class="text-end">
          <button class="btn btn-sm btn-danger" onclick="deletePost(${post.id})">Delete</button>
        </td>
      `;
      postTableBody.appendChild(row);
    });
  }

  // Add post
  postForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const title = document.querySelector("#title").value;
    const content = document.querySelector("#content").value;
    const author = document.querySelector("#author").value;
    await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ title, content, author })
    });
    postForm.reset();
    loadPosts();
  });

  // Delete post
  window.deletePost = async (id) => {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    loadPosts();
  };

  loadPosts();
});
