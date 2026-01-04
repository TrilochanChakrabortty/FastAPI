import { useState } from "react";

function CreateBlog() {
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");

  const createBlog = async (e) => {
    e.preventDefault();

    const response = await fetch("http://127.0.0.1:8000/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ title, body }),
    });

    if (response.ok) {
      alert("Blog created");
      setTitle("");
      setBody("");
    } else {
      alert("Error creating blog");
    }
  };

  return (
    <form onSubmit={createBlog}>
      <input
        placeholder="Title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
      />
      <textarea
        placeholder="Body"
        value={body}
        onChange={(e) => setBody(e.target.value)}
      />
      <button type="submit">Create Blog</button>
    </form>
  );
}

export default CreateBlog;
