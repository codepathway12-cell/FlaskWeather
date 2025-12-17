const submission = sessionStorage.getItem("submission");
submission == null && sessionStorage.setItem("submission", false);

const onSubmit = () => {
  sessionStorage.setItem("submission", true);
};

function visible() {
  const box_container = document.querySelector(".box-container");

  box_container.setAttribute(
    "style",
    `display: flex; animation: opacity 1s ease 1;`
  );
}

function invisible() {
  const box_container = document.querySelector(".box-container");

  box_container.setAttribute("style", `display: none;`);
}
const main_mood = document.querySelector(".main_mood");
if (sessionStorage.getItem("submission") == "true" && main_mood) {
  visible();
  sessionStorage.setItem("submission", false);
}
