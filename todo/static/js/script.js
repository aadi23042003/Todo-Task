document.getElementById("add-more").addEventListener("click", function() {
    const newField = document.createElement("input");
    newField.setAttribute("type", "text");
    newField.setAttribute("name", "tasks[]");  // Django will get this as a list
    newField.setAttribute("placeholder", "Enter task");
    newField.classList.add("form-control", "mb-2");
    document.getElementById("task-fields").appendChild(newField);
  });