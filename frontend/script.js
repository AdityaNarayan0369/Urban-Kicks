// 1. PRODUCT DATA ARRAY

// 1. PRODUCT DATA ARRAY (Now fetched from backend)
let products = [];

// Get the main container where products will be displayed

const productContainer = document.getElementById("product-container");

// --- FILTERING LOGIC VARIABLES ---

let currentGender = "men"; // Default to Men

let currentCategory = "all"; // Default to All categories
let searchQuery = "";

// --- SEARCH FUNCTION ---
function handleSearch() {
  // Grab the text from the search bar and make it lowercase
  searchQuery = document.getElementById("search-input").value.toLowerCase();
  
  // Make sure we are looking at the main shop page
  if (typeof showShop === 'function') showShop();
  
  // Apply the filters to update the screen
  applyFilters();
}

// 2. FUNCTION TO RENDER (DISPLAY) PRODUCTS

// 2. FUNCTION TO RENDER (DISPLAY) PRODUCTS [UPDATED FOR ANIMATION]

function renderProducts(productList) {
  productContainer.innerHTML = "";

  // Added 'index' to track the item number (0, 1, 2...)

  productList.forEach((product, index) => {
    // Calculate delay: 0.1 seconds per item

    // Item 1 = 0s, Item 2 = 0.1s, Item 3 = 0.2s...

    const delay = index * 0.1;

    const productCardHTML = `

<div class="product-card" data-id="${
      product.id
    }" style="animation-delay: ${delay}s">

<img src="${product.image}" alt="${product.name}" class="product-image">

<p class="brand-name">${product.brand}</p>

<h3 class="product-name">${product.name}</h3>

<p class="product-price">₹ ${product.price.toFixed(2)}</p>

<button class="add-to-cart-btn" onclick="addToCart(${
      product.id
    })">Add to Cart</button>

</div>

`;

    productContainer.innerHTML += productCardHTML;
  });
}

// 3. SET GENDER FUNCTION

function setGender(gender) {
  currentGender = gender;

  // Update the visual button style

  document
    .querySelectorAll(".gender-btn")
    .forEach((btn) => btn.classList.remove("active"));

  // Logic to select correct button

  const buttons = document.querySelectorAll(".gender-btn");

  if (gender === "men") buttons[0].classList.add("active");

  if (gender === "women") buttons[1].classList.add("active");

  // Ensure detail view is hidden when switching gender
  if (typeof showShop === 'function') showShop();
  applyFilters();
}

// 4. SET CATEGORY FUNCTION (UPDATED FOR ANIMATION)

function filterCategory(category, event) {
  currentCategory = category;

  // --- ANIMATION LOGIC START ---

  // This part ensures only the clicked link gets the underline

  if (event) {
    // 1. Remove 'active' class from all top nav links

    const navLinks = document.querySelectorAll(".category-nav a");

    navLinks.forEach((link) => link.classList.remove("active"));

    // 2. Add 'active' class to the clicked link

    event.target.classList.add("active");
  }

  // --- ANIMATION LOGIC END ---

  // Ensure detail view is hidden when switching category (covers footer links without event)
  if (typeof showShop === 'function') showShop();

  applyFilters();
}

// =========================================
// 5. FILTER FUNCTION (Upgraded with Search)
// =========================================
function applyFilters() {
    // 1. First, filter ONLY by Gender
    let filteredProducts = products.filter(product => product.gender === currentGender);

    // 2. Next, filter by Search Query (if they typed something)
    if (searchQuery.trim() !== "") {
        filteredProducts = filteredProducts.filter(product => 
            product.name.toLowerCase().includes(searchQuery) || 
            product.brand.toLowerCase().includes(searchQuery)
        );
    }

    // 3. Finally, Check the Category and Render
    if (currentCategory === 'all') {
        renderCategorySections(filteredProducts);
    } else {
        let categoryFiltered = filteredProducts.filter(product => product.category === currentCategory);
        productContainer.className = "grid-layout"; 
        productContainer.style.display = "grid"; 
        renderProducts(categoryFiltered);
    }
}

// =========================================
// 6. FUNCTION: RENDER SECTIONS
// =========================================
function renderCategorySections(productsToRender) {
    productContainer.innerHTML = ''; 
    // Remove the 'grid-layout' class because this container now holds ROWS, not cards directly
    productContainer.className = ""; 
    productContainer.style.display = "block";

    // Define the order you want them to appear
    const sections = ['tops', 'bottoms', 'shoes', 'accessories'];

    sections.forEach(cat => {
        // Filter products for this specific section
        const sectionProducts = productsToRender.filter(p => p.category === cat);

        // Only show the section if there are actual products in it
        if (sectionProducts.length > 0) {
            
            // 1. Create the Section Title
            const titleHTML = `<h2 class="section-header">${cat}</h2>`;
            
            // 2. Create a Grid Container for this section
            //  create a new div with class 'grid-layout' just for these items
            let gridHTML = `<div class="grid-layout" style="padding-top: 0;">`; // slightly less padding top
            
            sectionProducts.forEach((product, index) => {
                const delay = index * 0.05; // Faster animation for sections
                gridHTML += `
                    <div class="product-card" data-id="${product.id}" style="animation-delay: ${delay}s">
                        <img src="${product.image}" alt="${product.name}" class="product-image" onclick="openProductDetail(${product.id})">
                        <div onclick="openProductDetail(${product.id})">
                            <p class="brand-name">${product.brand}</p>
                            <h3 class="product-name">${product.name}</h3>
                            <p class="product-price">₹ ${product.price.toFixed(2)}</p>
                        </div>
                        <button class="add-to-cart-btn" onclick="addToCart(${product.id})">Add to Cart</button>
                    </div>
                `;
            });
            
            gridHTML += `</div>`; // Close grid div

            // 3. Add both to the main container
            productContainer.innerHTML += (titleHTML + gridHTML);
        }
    });
}

// Initial Load
document.addEventListener("DOMContentLoaded", () => {
  fetchProducts(); // <--- Change this line
  updateNavUI();
});
// --- LOGIN SIDEBAR LOGIC ---

function toggleLogin() {
  const sidebar = document.getElementById("login-sidebar");

  const overlay = document.getElementById("overlay");

  // Toggle the 'active' class

  sidebar.classList.toggle("active");

  overlay.classList.toggle("active");
}

// --- CART LOGIC ---

let cart = []; // Array to store cart items

// 1. Add to Cart Function

function addToCart(productId) {
  // Find the product details from your 'products' array

  const product = products.find((p) => p.id === productId);

  // Check if item already exists in cart

  const existingItem = cart.find((item) => item.id === productId);

  if (existingItem) {
    existingItem.quantity++; // Just increase quantity
  } else {
    // Add new item with quantity 1

    cart.push({ ...product, quantity: 1 });
  }

  // Optional: Show a quick alert or toast

  alert(`${product.name} added to cart!`);

  // If the cart page is currently open, refresh it

  if (document.getElementById("cart-page").style.display === "block") {
    renderCartPage();
  }
}

// 2. Open Cart Page (Switch View)

function openCartPage() {
  // Hide Products

  const pc = document.getElementById("product-container");
  if (pc) pc.style.display = "none";

  const detailView = document.getElementById('product-detail-view');
  if (detailView) detailView.style.display = 'none';

  const catNav = document.querySelector(".category-nav");
  if (catNav) catNav.style.display = "none"; // Optional: Hide nav

  const genderToggle = document.querySelector(".gender-toggle");
  if (genderToggle) genderToggle.style.display = "none"; // Optional: Hide gender

  // Show Cart
  const cartPage = document.getElementById("cart-page");
  if (cartPage) cartPage.style.display = "block";

  renderCartPage();
}

// 3. Show Shop (Switch Back)

// 3. Show Shop (Switch Back)
function showShop() {
  const cartPage = document.getElementById("cart-page");
  if (cartPage) cartPage.style.display = "none";

  // --- ADDED THESE TWO LINES ---
  const ordersPage = document.getElementById("orders-page");
  if (ordersPage) ordersPage.style.display = "none";

  const pc = document.getElementById("product-container");
  if (pc) pc.style.display = "grid";

  const catNav = document.querySelector(".category-nav");
  if (catNav) catNav.style.display = "flex";

  const genderToggle = document.querySelector(".gender-toggle");
  if (genderToggle) genderToggle.style.display = "flex";

  const detailView = document.getElementById('product-detail-view');
  if (detailView) detailView.style.display = 'none';
}

// 4. Render Cart HTML

function renderCartPage() {
  const tableBody = document.getElementById("cart-table-body");

  const emptyMsg = document.getElementById("empty-cart-msg");

  const cartContent = document.getElementById("cart-content");

  // Check if empty

  if (cart.length === 0) {
    emptyMsg.style.display = "block";

    cartContent.style.display = "none";

    return;
  }

  // If not empty, show content

  emptyMsg.style.display = "none";

  cartContent.style.display = "block";

  // Clear current table

  tableBody.innerHTML = "";

  let subtotal = 0;

  // Loop through cart items

  cart.forEach((item) => {
    const itemTotal = item.price * item.quantity;

    subtotal += itemTotal;

    const row = `

<tr>

<td>

<div class="cart-product-info">

<img src="${item.image}" alt="${item.name}" class="cart-img">

<div class="cart-details">

<h4>${item.name}</h4>

<p>Brand: ${item.brand}</p>

</div>

</div>

</td>

<td style="text-align: center;">₹ ${item.price}</td>

<td>

<div class="qty-control">

<button class="qty-btn" onclick="updateQty(${item.id}, -1)">-</button>

<span class="qty-display">${item.quantity}</span>

<button class="qty-btn" onclick="updateQty(${item.id}, 1)">+</button>

</div>

</td>

<td style="text-align: center; font-weight: bold;">₹ ${itemTotal.toFixed(
      2
    )}</td>

<td style="text-align: center;">

<button class="remove-btn" onclick="removeFromCart(${item.id})">Remove</button>

</td>

</tr>

`;

    tableBody.innerHTML += row;
  });

  // Update Summary

  document.getElementById("cart-subtotal").innerText = `₹ ${subtotal.toFixed(
    2
  )}`;

  document.getElementById("cart-total").innerText = `₹ ${subtotal.toFixed(2)}`;
}

// 5. Update Quantity

function updateQty(id, change) {
  const item = cart.find((x) => x.id === id);

  if (item) {
    item.quantity += change;

    if (item.quantity < 1) item.quantity = 1; // Prevent 0

    renderCartPage();
  }
}

// 6. Remove Item

function removeFromCart(id) {
  cart = cart.filter((item) => item.id !== id);

  renderCartPage();
}

// --- PRODUCT DETAIL PAGE LOGIC ---

// 1. Function to Open Product Detail

function openProductDetail(id) {
  // Find the product

  const product = products.find((p) => p.id === id);

  if (!product) return;

  // Populate HTML elements with product data

  document.getElementById("detail-img-main").src = product.image;

  document.getElementById("detail-img-secondary").src = product.image; // Using same img for demo

  document.getElementById("detail-category").innerText = product.category;

  document.getElementById("detail-name").innerText = product.name;

  document.getElementById("detail-brand").innerText = product.brand;

  document.getElementById("detail-title").innerText = product.name;

  document.getElementById(
    "detail-price"
  ).innerText = `₹ ${product.price.toFixed(2)}`;

  // Configure the "Add to Bag" button to add THIS specific product

  const addBtn = document.getElementById("detail-add-btn");

  // Remove old event listeners to prevent adding multiple times

  const newBtn = addBtn.cloneNode(true);

  addBtn.parentNode.replaceChild(newBtn, addBtn);

  newBtn.addEventListener("click", () => {
    addToCart(product.id);
  });

  // Switch Views

  document.getElementById("product-container").style.display = "none";

  document.getElementById("cart-page").style.display = "none";

  document.querySelector(".category-nav").style.display = "none"; // Optional clean look

  document.querySelector(".gender-toggle").style.display = "none";

  document.getElementById("product-detail-view").style.display = "block";

  // Scroll to top

  window.scrollTo(0, 0);
}


// 2. STANDARD RENDER FUNCTION (Used when a specific category is clicked)
function renderProducts(productList) {
    // Ensure the container is set to Grid Mode
    productContainer.className = "grid-layout";
    productContainer.style.display = "grid";
    productContainer.innerHTML = ''; 

    if(productList.length === 0) {
        productContainer.innerHTML = '<p style="text-align:center; grid-column: 1/-1;">No products found in this category.</p>';
        return;
    }

    productList.forEach((product, index) => {
        const delay = index * 0.1; 
        const productCardHTML = `
            <div class="product-card" data-id="${product.id}" style="animation-delay: ${delay}s">
                <img src="${product.image}" alt="${product.name}" class="product-image" onclick="openProductDetail(${product.id})">
                <div onclick="openProductDetail(${product.id})">
                    <p class="brand-name">${product.brand}</p>
                    <h3 class="product-name">${product.name}</h3>
                    <p class="product-price">₹ ${product.price.toFixed(2)}</p>
                </div>
                <button class="add-to-cart-btn" onclick="addToCart(${product.id})">Add to Cart</button>
            </div>
        `;
        productContainer.innerHTML += productCardHTML;
    });
}
// --- FETCH DATA FROM PYTHON BACKEND ---
async function fetchProducts() {
  try {
    // Call the Flask API
    const response = await fetch('http://127.0.0.1:5001/api/products');
    
    // Update the empty products array with the database data
    products = await response.json();
    
    // Now that we have the data, render the products on the screen
    applyFilters();
  } catch (error) {
    console.error("Error fetching products:", error);
    document.getElementById("product-container").innerHTML = 
      "<p style='text-align:center; grid-column: 1/-1;'>Failed to load products. Is the Python server running?</p>";
  }
}
// --- HANDLE LOGIN FUNCTION ---

// --- AUTH TOGGLE LOGIC ---
let isLoginMode = true;

function toggleAuthMode() {
  isLoginMode = !isLoginMode;
  
  const loginForm = document.getElementById('loginForm');
  const registerForm = document.getElementById('registerForm');
  const authTitle = document.getElementById('auth-title');
  const toggleText = document.getElementById('auth-toggle-text');

  if (isLoginMode) {
    // Show Login
    loginForm.style.display = 'block';
    registerForm.style.display = 'none';
    authTitle.innerText = 'Sign In to Urban Kicks';
    toggleText.innerHTML = `Don't have an account? <span onclick="toggleAuthMode()" style="color: #000; font-weight: bold; cursor: pointer; text-decoration: underline;">Sign Up</span>`;
  } else {
    // Show Register
    loginForm.style.display = 'none';
    registerForm.style.display = 'block';
    authTitle.innerText = 'Create an Account';
    toggleText.innerHTML = `Already have an account? <span onclick="toggleAuthMode()" style="color: #000; font-weight: bold; cursor: pointer; text-decoration: underline;">Sign In</span>`;
  }
}
async function handleLogin(event) {
  event.preventDefault(); // Stop the page from reloading
  
  const usernameInput = document.getElementById("username").value;
  const passwordInput = document.getElementById("password").value;

  try {
    const response = await fetch('http://127.0.0.1:5001/api/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        username: usernameInput,
        password: passwordInput
      })
    });

    const data = await response.json();

    if (response.ok) {
      alert(`Welcome back, ${data.username}!`);
      toggleLogin(); // Close the sidebar
      
      localStorage.setItem("loggedInUser", data.username); // Save to memory
      updateNavUI(); // Change the navbar text
      
      // --- INSTANTLY SHOW ADMIN BUTTON IF LOGGED IN AS ADMIN ---
      const adminLink = document.getElementById('admin-link');
      if (data.username === 'admin' && adminLink) {
          adminLink.style.display = 'inline';
      }
      // ---------------------------------------------------------
      
    } else {
      alert(data.message); // Shows "Invalid username or password"
    }
  } catch (error) {
    console.error("Login error:", error);
    alert("Could not connect to the server.");
  }
}
// --- HANDLE REGISTER FUNCTION ---
async function handleRegister(event) {
    event.preventDefault(); // Stop the page from reloading
    
    const regUsername = document.getElementById("reg-username").value;
    const regPassword = document.getElementById("reg-password").value;
    
    // 1. GRAB THE SECURITY ANSWER
    const regSecurity = document.getElementById("reg-security").value; 

    // 2. MAKE SURE IT ISN'T EMPTY
    if (!regUsername || !regPassword || !regSecurity) {
        alert("Please fill in all fields, including the security question.");
        return;
    }

    try {
        const response = await fetch('http://127.0.0.1:5001/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: regUsername,
                password: regPassword,
                // 3. SEND IT TO PYTHON (Must be spelled exactly like this)
                security_answer: regSecurity 
            })
        });

        const data = await response.json();

        if (response.ok) {
            alert(data.message); // "Registration successful!"
            showLoginForm(); // Send them back to login
        } else {
            alert(data.message); // Shows "Username already exists!"
        }
    } catch (error) {
        console.error("Register error:", error);
        alert("Could not connect to the server.");
    }
}
// --- LOGOUT & UI UPDATE LOGIC ---
function updateNavUI() {
  const navBtn = document.getElementById("auth-nav-btn");
  const ordersBtn = document.getElementById("orders-nav-btn"); // Get the new button
  const user = localStorage.getItem("loggedInUser"); 

  if (user) {
    navBtn.innerText = `Logout (${user})`;
    navBtn.onclick = handleLogout;
    if (ordersBtn) ordersBtn.style.display = "inline"; // Show Orders link
  } else {
    navBtn.innerText = "Sign In";
    navBtn.onclick = toggleLogin;
    if (ordersBtn) ordersBtn.style.display = "none"; // Hide Orders link
  }
}

function handleLogout() {
  localStorage.removeItem("loggedInUser"); // Delete user from memory
  alert("You have been logged out.");
  updateNavUI(); // Refresh the button
  
  // --- INSTANTLY HIDE THE ADMIN BUTTON ---
  const adminLink = document.getElementById('admin-link');
  if (adminLink) {
      adminLink.style.display = 'none';
  }
  // ---------------------------------------
}

// --- PROCESS CHECKOUT FUNCTION ---
async function processCheckout() {
  // 1. Check if cart is empty
  if (cart.length === 0) {
    alert("Your cart is empty!");
    return;
  }

  // 2. Check if user is logged in
  const loggedInUser = localStorage.getItem("loggedInUser");
  if (!loggedInUser) {
    alert("Please Sign In or Sign Up to complete your purchase.");
    toggleLogin(); // Open the login sidebar
    return;
  }

  // 3. Calculate the exact total
  let totalAmount = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);

  try {
    // 4. Send the data to the Flask server
    const response = await fetch('http://127.0.0.1:5001/api/checkout', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        username: loggedInUser,
        cart: cart,
        total: totalAmount
      })
    });

    const data = await response.json();

    if (response.ok) {
      alert(`Success! ${data.message} Your Order ID is: #${data.order_id}`);
      
      // Clear the cart on the frontend
      cart = [];
      renderCartPage(); 
      showShop(); // Send them back to the shop view
    } else {
      alert("Checkout failed: " + data.message);
    }
  } catch (error) {
    console.error("Checkout error:", error);
    alert("Could not connect to the server to process checkout.");
  }
}
// --- ORDERS PAGE LOGIC ---
async function openOrdersPage() {
  const loggedInUser = localStorage.getItem("loggedInUser");
  if (!loggedInUser) {
    alert("Please log in to view your orders.");
    return;
  }

  // 1. Hide everything else and show the Orders page
  const pc = document.getElementById("product-container");
  if (pc) pc.style.display = "none";
  
  const cartPage = document.getElementById("cart-page");
  if (cartPage) cartPage.style.display = "none";
  
  const detailView = document.getElementById("product-detail-view");
  if (detailView) detailView.style.display = "none";
  
  const catNav = document.querySelector(".category-nav");
  if (catNav) catNav.style.display = "none";
  
  const genderToggle = document.querySelector(".gender-toggle");
  if (genderToggle) genderToggle.style.display = "none";
  
  const ordersPage = document.getElementById("orders-page");
  if (ordersPage) ordersPage.style.display = "block";

  const ordersContainer = document.getElementById("orders-container");
  if (!ordersContainer) {
    console.error("orders-container div is missing from HTML!");
    return;
  }
  ordersContainer.innerHTML = "<p style='text-align: center; margin-top: 20px;'>Loading your orders...</p>"; 

  try {
    // 2. Fetch orders from the backend
    const response = await fetch(`http://127.0.0.1:5001/api/orders/${loggedInUser}`);
    const orders = await response.json();

    // 3. Render the orders
    if (orders.length === 0) {
      ordersContainer.innerHTML = "<p style='text-align: center; margin-top: 20px;'>You haven't placed any orders yet!</p>";
      return;
    }

    let ordersHTML = "";
    orders.reverse().forEach(order => {
      let itemsList = order.items.map(item => 
        `<li>${item.quantity}x ${item.name} (₹${item.price.toFixed(2)})</li>`
      ).join('');

      // Inside openOrdersPage() ... replace the existing ordersHTML += block with this:
      ordersHTML += `
        <div style="border: 1px solid #ddd; padding: 20px; border-radius: 8px; margin-bottom: 20px; background-color: #f9f9f9;">
          <h3 style="margin-bottom: 10px; border-bottom: 1px solid #eee; padding-bottom: 10px; display: flex; justify-content: space-between; align-items: center;">
            <span>Order #${order.id}</span>
            <div>
              <span style="color: #28a745; margin-right: 15px; font-weight: bold;">${order.status}</span>
              <button onclick="cancelOrder(${order.id})" style="background-color: #dc3545; color: white; border: none; padding: 6px 12px; border-radius: 4px; cursor: pointer; font-size: 14px; font-weight: bold;">Cancel</button>
            </div>
          </h3>
          <p style="font-weight: bold; margin-bottom: 15px;">Total: ₹${order.total_amount.toFixed(2)}</p>
          <ul style="list-style-position: inside; color: #555; font-size: 14px; line-height: 1.6;">
            ${itemsList}
          </ul>
        </div>
      `;
    });

    ordersContainer.innerHTML = ordersHTML;
  } catch (error) {
    console.error("Error fetching orders:", error);
    ordersContainer.innerHTML = "<p style='text-align: center; color: red;'>Failed to load orders. Make sure the Python server is running.</p>";
  }
}
// --- CANCEL ORDER LOGIC ---
async function cancelOrder(orderId) {
  // 1. Ask the user to confirm
  const confirmCancel = confirm("Are you sure you want to cancel this order?");
  if (!confirmCancel) return;

  try {
    // 2. Send the DELETE request to Python (Port 5001)
    const response = await fetch(`http://127.0.0.1:5001/api/orders/${orderId}`, {
      method: 'DELETE'
    });

    if (response.ok) {
      alert("Order has been successfully cancelled and removed.");
      openOrdersPage(); // Refresh the list to show it's gone!
    } else {
      alert("Failed to cancel the order.");
    }
  } catch (error) {
    console.error("Error cancelling order:", error);
    alert("Could not connect to the server.");
  }
}
// --- ADMIN BUTTON VISIBILITY CHECK ---
// Wait for the page to fully load before checking
// --- ADMIN BUTTON VISIBILITY CHECK (ON PAGE LOAD) ---
document.addEventListener('DOMContentLoaded', () => {
    // Look for the exact key your login function uses!
    const currentUsername = localStorage.getItem('loggedInUser'); 
    const adminLink = document.getElementById('admin-link');
    
    // If the user is admin, show the link. Otherwise, keep it hidden.
    if (currentUsername === 'admin' && adminLink) {
        adminLink.style.display = 'inline';
    } else if (adminLink) {
        adminLink.style.display = 'none';
    }
});
// --- SIZE SELECTION LOGIC ---
let selectedProductSize = null; // Memory for the cart

function selectSize(clickedButton, size) {
    // 1. Find all buttons and remove the 'selected' look
    const allButtons = document.querySelectorAll('.size-btn');
    allButtons.forEach(btn => {
        btn.style.backgroundColor = "white";
        btn.style.color = "black";
    });

    // 2. Make the clicked button turn Black
    clickedButton.style.backgroundColor = "black";
    clickedButton.style.color = "white";

    // 3. Save the size to memory!
    selectedProductSize = size;
    console.log("User selected size: " + selectedProductSize);
}
// --- FORGOT PASSWORD UI TOGGLES ---
// --- UI TOGGLE FUNCTIONS (SAFE VERSIONS) ---
function showLoginForm() {
    const resetForm = document.getElementById('reset-form');
    const registerForm = document.getElementById('registerForm');
    const loginForm = document.getElementById('loginForm'); // Check your exact HTML ID here
    const authTitle = document.getElementById('auth-title');

    // Only change the style if the element actually exists on the page!
    if (resetForm) resetForm.style.display = 'none';
    if (registerForm) registerForm.style.display = 'none';
    if (loginForm) loginForm.style.display = 'block';
    if (authTitle) authTitle.innerText = 'Sign In to Urban Kicks';
}

function showResetForm() {
    const loginForm = document.getElementById('loginForm');
    const registerForm = document.getElementById('registerForm');
    const resetForm = document.getElementById('reset-form');
    const authTitle = document.getElementById('auth-title');

    if (loginForm) loginForm.style.display = 'none';
    if (registerForm) registerForm.style.display = 'none';
    if (resetForm) resetForm.style.display = 'block';
    if (authTitle) authTitle.innerText = 'Reset Password';
}
// --- RESET PASSWORD FETCH LOGIC ---
async function handlePasswordReset() {
    const resetUsername = document.getElementById('reset-username').value;
    const resetNewPassword = document.getElementById('reset-new-password').value;
    // 1. GRAB THE SECURITY ANSWER FROM THE HTML
    const resetSecurityAnswer = document.getElementById('reset-security-answer').value;

    // 2. MAKE SURE THEY FILLED OUT ALL THREE BOXES
    if (!resetUsername || !resetNewPassword || !resetSecurityAnswer) {
        alert("Please fill in all fields, including the security question.");
        return;
    }

    try {
        const response = await fetch('http://127.0.0.1:5001/api/reset-password', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: resetUsername,
                new_password: resetNewPassword,
                // 3. SEND THE GUESS TO PYTHON
                security_answer: resetSecurityAnswer
            })
        });

        const data = await response.json();

        if (response.ok) {
            alert(data.message); // Shows "Password updated successfully!"
            showLoginForm(); // Send them back to the login screen
        } else {
            alert(data.message); // Shows "Security answer is incorrect!" or "User not found"
        }
    } catch (error) {
        console.error("Reset error:", error);
        alert("Could not connect to the server.");
    }
}
// --- FORGOT PASSWORD UI TOGGLES ---
// --- BULLETPROOF UI TOGGLES ---
function showLoginForm() {
    // Hide reset and register
    document.getElementById('reset-form')?.style.setProperty('display', 'none');
    document.getElementById('registerForm')?.style.setProperty('display', 'none');
    
    // Show login (checking both spelling variations just in case!)
    document.getElementById('loginForm')?.style.setProperty('display', 'block');
    document.getElementById('login-form')?.style.setProperty('display', 'block');
    
    // Change Title
    const authTitle = document.getElementById('auth-title');
    if (authTitle) authTitle.innerText = 'Sign In to Urban Kicks';
}

function showResetForm() {
    // Hide login and register
    document.getElementById('loginForm')?.style.setProperty('display', 'none');
    document.getElementById('login-form')?.style.setProperty('display', 'none');
    document.getElementById('registerForm')?.style.setProperty('display', 'none');
    
    // Show reset
    document.getElementById('reset-form')?.style.setProperty('display', 'block');
    
    // Change Title
    const authTitle = document.getElementById('auth-title');
    if (authTitle) authTitle.innerText = 'Reset Password';
}

