// HEADER MENU CLICK ACTIVE

const menuItems = document.querySelectorAll("header ul.middle li a");

menuItems.forEach((link) => {
  link.addEventListener("click", function (event) {
    event.preventDefault();

    menuItems.forEach((item) => item.parentElement.classList.remove("active"));

    this.parentElement.classList.add("active");
  });
});


// HAMBERGER MENU IN HEADER

let Btn = document.querySelector("header div.menubar");
let Btn1 = document.querySelector("header div.menubar div.singleBar1");
let Btn2 = document.querySelector("header div.menubar div.singleBar2");
let Btn3 = document.querySelector("header div.menubar div.singleBar3");
let navMenu = document.querySelector("header ul.middle");

function toggle() {
  Btn.classList.toggle("an");
  Btn1.classList.toggle("an");
  Btn2.classList.toggle("an");
  Btn3.classList.toggle("an");
  navMenu.classList.toggle("show");

  if (navMenu.classList.contains("show")) {
    document.body.style.overflow = "hidden";
  } else {
    document.body.style.overflow = "auto";
  }
}

Btn.addEventListener("click", toggle);

