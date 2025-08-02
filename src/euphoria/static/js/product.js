// PRODUCT SELECTER ACTIVE

const listItemS = document.querySelectorAll(
  "section#productPage section.productPage div.left ul li"
);
const upButton = document.querySelector(
  "section#productPage section.productPage div.left img.up"
);
const downButton = document.querySelector(
  "section#productPage section.productPage div.left img.down"
);

let selectedIndex = 0;

function updateSelection() {
  listItemS.forEach((li, index) => {
    li.classList.remove("selected");
    if (index === selectedIndex) {
      li.classList.add("selected");
    }
  });
}

if (upButton && downButton) {
  upButton.addEventListener("click", function () {
    if (selectedIndex > 0) {
      selectedIndex--;
      updateSelection();
    }
  });

  downButton.addEventListener("click", function () {
    if (selectedIndex < listItemS.length - 1) {
      selectedIndex++;
      updateSelection();
    }
  });

  updateSelection();
}

// MENS PRODUCT REDIRECTING

// WOMENS PRODUCT REDIRECTING

// SIZE SELECTION ACTIVE

const sizeOptions = document.querySelectorAll(".sizes li");

sizeOptions.forEach((option) => {
  option.addEventListener("click", function () {
    sizeOptions.forEach((item) => item.classList.remove("active"));

    this.classList.add("active");
  });
});

// COLOUR SELECTION ACTIVE

const colorOptions = document.querySelectorAll(".color li");

colorOptions.forEach((option) => {
  option.addEventListener("click", function () {
    colorOptions.forEach((item) => item.classList.remove("active"));
    this.classList.add("active");
  });
});

// PRODUCT DESCRIPTION TAB ACTIVE

const listItems = document.querySelectorAll(
  "section#productPage section.wrapper section.productDescription div.left ul li"
);

if (listItems.length > 0) {
  listItems[0].classList.add("active");

  listItems.forEach((item) => {
    item.addEventListener("click", function () {
      listItems.forEach((li) => li.classList.remove("active"));
      this.classList.add("active");
    });
  });
}

// FOOTER CATEGORY MENU

const menu = document.querySelector(".toggleDown");
const arrow = document.querySelector(".popular img");

arrow.addEventListener("click", function () {
  menu.classList.toggle("show");
  arrow.classList.toggle("rotate");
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

// SEARCHBAR ACTIVE

let searchBtn = document.querySelector("header ul.right li img.searchIcon");
let searchInput = document.querySelector("header ul.right li.input input");

function showSearch() {
  searchInput.classList.toggle("showinput");
}

searchBtn.addEventListener("click", showSearch);

// HEADER MENU CLICK ACTIVE

const menuItems = document.querySelectorAll("header ul.middle li a");

menuItems.forEach((link) => {
  link.addEventListener("click", function (event) {
    event.preventDefault();

    menuItems.forEach((item) => item.parentElement.classList.remove("active"));

    this.parentElement.classList.add("active");
  });
});
