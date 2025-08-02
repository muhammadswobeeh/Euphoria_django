// HOME PAGE SLIDER

let currentIndex = 0;
const slides = document.querySelectorAll(".slider-section .slide");
const totalSlides = slides.length;
const indicatorContainer = document.createElement("div");
indicatorContainer.classList.add("dots-container");
document.querySelector(".slider-container").appendChild(indicatorContainer);

for (let i = 0; i < totalSlides; i++) {
  const dot = document.createElement("span");
  dot.classList.add("dot");
  if (i === 0) dot.classList.add("active");
  dot.setAttribute("data-index", i);
  dot.addEventListener("click", () => {
    showSlide(i);
  });
  indicatorContainer.appendChild(dot);
}

function showSlide(index) {
  currentIndex = index;

  if (currentIndex >= totalSlides) currentIndex = 0;
  if (currentIndex < 0) currentIndex = totalSlides - 1;

  const offset = -currentIndex * 100 + "%";
  document.querySelector(".slider").style.transform =
    "translateX(" + offset + ")";

  document.querySelectorAll(".dot").forEach((dot, i) => {
    dot.classList.toggle("active", i === currentIndex);
  });
}

setInterval(() => {
  showSlide((currentIndex + 1) % totalSlides);
}, 5000);

// SLIDER CONTROLS

function nextSlide() {
  if (currentIndex < totalSlides - 1) {
    showSlide(currentIndex + 1);
  }
}

function prevSlide() {
  if (currentIndex > 0) {
    showSlide(currentIndex - 1);
  }
}

showSlide(currentIndex);

// NEW ARRIVAL PRODUCTS SLIDER

const arrivalSliderTrack = document.querySelector("#arrival #sliderTrack");
const arrivalPrevBtn = document.querySelector("#arrival #prevBtn");
const arrivalNextBtn = document.querySelector("#arrival #nextBtn");
const arrivalSlides = arrivalSliderTrack.querySelectorAll(".slide");
const arrivalTotalSlides = arrivalSlides.length;

let arrivalCurrentIndex = 0;
let arrivalSlidesPerView = calculateSlidesPerView();

function calculateSlidesPerView() {
  const width = window.innerWidth;
  if (width < 480) return 1;
  if (width < 768) return 2;
  return 4;
}

function updateArrivalSliderPosition() {
  arrivalSlidesPerView = calculateSlidesPerView();
  const slideWidth = arrivalSlides[0].offsetWidth;
  const newTransform = -arrivalCurrentIndex * slideWidth;
  arrivalSliderTrack.style.transform = `translateX(${newTransform}px)`;
}

function nextArrivalSlide() {
  if (arrivalCurrentIndex < arrivalTotalSlides - arrivalSlidesPerView) {
    arrivalCurrentIndex++;
    updateArrivalSliderPosition();
  }
}

function prevArrivalSlide() {
  if (arrivalCurrentIndex > 0) {
    arrivalCurrentIndex--;
    updateArrivalSliderPosition();
  }
}

arrivalNextBtn.addEventListener("click", nextArrivalSlide);
arrivalPrevBtn.addEventListener("click", prevArrivalSlide);
window.addEventListener("resize", () => {
  updateArrivalSliderPosition();
});

updateArrivalSliderPosition();

// MENS PRODUCTS LIST

// WOMENS PRODUCTS LIST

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

// FEEDBACK INDICATOR

const carousel = document.querySelector(
  "section#feedback-section div.carousel"
);
const dotss = document.querySelectorAll("section#feedback-section span.dotfd");
let currentIndexx = 0;
let isAutoScrolling = false;
let autoScrollInterval;

function updateDots(index) {
  dotss.forEach((dot) => dot.classList.remove("activesfd"));
  dotss[index].classList.add("activesfd");
  currentIndexx = index;
}

function scrollToSlide(index) {
  const slideWidth = document.querySelector(
    "section#feedback-section div.carousel div.carousel-item"
  ).offsetWidth;
  carousel.scrollLeft = slideWidth * index;
}

function currentSlidefd(index) {
  isAutoScrolling = true;

  updateDots(index);

  scrollToSlide(index);

  setTimeout(() => {
    isAutoScrolling = false;
  }, 450);
}

currentSlidefd(0);

autoScrollInterval = setInterval(() => {
  const nextIndex = (currentIndexx + 1) % dotss.length;
  currentSlidefd(nextIndex);
}, 4000);

dotss.forEach((dot, index) => {
  dot.addEventListener("click", () => {
    clearInterval(autoScrollInterval);

    currentSlidefd(index);

    autoScrollInterval = setInterval(() => {
      const nextIndex = (currentIndexx + 1) % dotss.length;
      currentSlidefd(nextIndex);
    }, 4000);
  });
});

carousel.addEventListener("scroll", () => {
  if (isAutoScrolling) {
    return;
  }

  const slideWidth = document.querySelector(
    "section#feedback-section div.carousel div.carousel-item"
  ).offsetWidth;
  const index = Math.round(carousel.scrollLeft / slideWidth);

  if (index !== currentIndexx && index >= 0 && index < dotss.length) {
    updateDots(index);
  }
});

// SEARCHBAR ACTIVE

let searchBtn = document.querySelector("header ul.right li img.searchIcon");
let searchInput = document.querySelector("header ul.right li.input input");

function showSearch() {
  searchInput.classList.toggle("showinput");
}

searchBtn.addEventListener("click", showSearch);

// FOOTER CATEGORY MENU

const menu = document.querySelector(".toggleDown");
const arrow = document.querySelector(".popular img");

arrow.addEventListener("click", function () {
  menu.classList.toggle("show");
  arrow.classList.toggle("rotate");
});

const showProfile = document.getElementById("userProfileImage");
const profileDetails = document.getElementById("userName");

showProfile.addEventListener("click", function (e) {
  profileDetails.classList.toggle("activeShow");
});

function toggleDropdown() {
  const dropdown = document.getElementById("userDropdown");
  dropdown.style.display =
    dropdown.style.display === "block" ? "none" : "block";
}

// Optional: Hide when clicking outside
document.addEventListener("click", function (e) {
  const li = document.getElementById("accountLi");
  const dropdown = document.getElementById("userDropdown");
  if (dropdown && !li.contains(e.target)) {
    dropdown.style.display = "none";
  }
});
