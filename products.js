
// SHOPSPHERE PRODUCT CATALOG

const searchInput = document.getElementById("productSearch");

const categoryFilter = document.getElementById("categoryFilter");

const priceSort = document.getElementById("priceSort");

const productGrid = document.getElementById("productGrid");

const productCount = document.getElementById("productCount");

const noProducts = document.getElementById("noProducts");


// GET ALL PRODUCT CARDS

const allProducts = Array.from(
    document.querySelectorAll(".catalog-card")
);


// FILTER AND SORT PRODUCTS

function filterProducts() {

    const searchValue = searchInput.value.toLowerCase().trim();

    const selectedCategory = categoryFilter.value;

    const sortValue = priceSort.value;

    let filteredProducts = allProducts.filter(product => {

        const name = product.dataset.name;

        const category = product.dataset.category;

        const matchesSearch = name.includes(searchValue);

        const matchesCategory =
            selectedCategory === "All" ||
            category === selectedCategory;

        return matchesSearch && matchesCategory;

    });


    // SORT BY PRICE

    if (sortValue === "low") {

        filteredProducts.sort((a, b) => {

            return Number(a.dataset.price) -
                   Number(b.dataset.price);

        });

    }

    else if (sortValue === "high") {

        filteredProducts.sort((a, b) => {

            return Number(b.dataset.price) -
                   Number(a.dataset.price);

        });

    }


    // HIDE ALL PRODUCTS FIRST

    allProducts.forEach(product => {

        product.style.display = "none";

    });


    // DISPLAY FILTERED PRODUCTS

    filteredProducts.forEach(product => {

        product.style.display = "block";

        productGrid.appendChild(product);

    });


    // UPDATE PRODUCT COUNT

    productCount.textContent = filteredProducts.length;


    // SHOW EMPTY MESSAGE

    noProducts.hidden = filteredProducts.length !== 0;

}


// EVENT LISTENERS

searchInput.addEventListener("input", filterProducts);

categoryFilter.addEventListener("change", filterProducts);

priceSort.addEventListener("change", filterProducts);
