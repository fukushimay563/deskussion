const form = document.querySelector("#topic-form");
const category = document.querySelector("#category");
const topic = document.querySelector("#topic");
const anotherButton = document.querySelector("#another-topic");

async function generateTopic() {
  const response = await fetch(`/api/topic?category=${encodeURIComponent(category.value)}`);
  if (!response.ok) {
    topic.textContent = "Sorry, a topic could not be generated. Please try again.";
    return;
  }
  const data = await response.json();
  topic.textContent = data.topic;
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  generateTopic();
});

anotherButton.addEventListener("click", generateTopic);
