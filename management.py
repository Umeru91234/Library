import streamlit as st
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="My Library",
    layout="wide",
)

# ----------------- CUSTOM CSS -----------------
st.markdown("""
<style>
.sidebar-title {
    font-size: 25px;
    font-weight: 700;
    padding: 10px 0;
}
.gradient-box {
    background: linear-gradient(135deg, #7b2ff7, #6454f0, #27a4ff);
    padding: 40px;
    border-radius: 20px;
    color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}
input, textarea {
    border-radius: 10px !important;
}
.stButton button {
    background: linear-gradient(135deg, #6a5af9, #7b2ff7);
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown("### 📚 My Library", unsafe_allow_html=True)

    menu = option_menu(
        "Menu",
        ["Add Book", "Remove Book", "Search Books", "View All Books", "Statistics"],
        icons=["plus-circle", "trash", "search", "book", "bar-chart"],
        menu_icon="magic",
        default_index=0,
        styles={
            "container": {"padding": "0", "background-color": "#111"},
            "icon": {"font-size": "18px"},
            "nav-link": {"font-size": "17px", "padding": "12px"},
            "nav-link-selected": {"background-color": "#6a5af9"},
        }
    )

# ----------------- DATA STORE -----------------
if "books" not in st.session_state:
    st.session_state.books = []

# ----------------- PAGES -----------------

# ⭐ Add Book Page
# ⭐ Add Book Page
if menu == "Add Book":
    st.markdown("## ➕ Add a New Book")

    title = st.text_input("Book Title")
    author = st.text_input("Author")
    year = st.text_input("Year")

    if st.button("Add Book"):
        if title and author and year:
            st.session_state.books.append({
                "title": title,
                "author": author,
                "year": year
            })
            st.success("Book added successfully!")
        else:
            st.error("Please fill all fields.")


    st.markdown("</div>", unsafe_allow_html=True)

# ⭐ Remove Book
elif menu == "Remove Book":
    st.header("🗑 Remove a Book")
    if st.session_state.books:
        book_titles = [b["title"] for b in st.session_state.books]
        choice = st.selectbox("Select Book", book_titles)

        if st.button("Remove"):
            st.session_state.books = [b for b in st.session_state.books if b["title"] != choice]
            st.success("Removed!")
    else:
        st.info("No books available.")

# ⭐ Search Books
elif menu == "Search Books":
    st.header("🔍 Search Books")
    query = st.text_input("Enter book title to search...")

    if query:
        results = [b for b in st.session_state.books if query.lower() in b["title"].lower()]
        st.write(results if results else "No matching books found.")

# ⭐ View All Books
elif menu == "View All Books":
    st.header("📘 All Books")
    if st.session_state.books:
        st.table(st.session_state.books)
    else:
        st.info("No books available.")

# ⭐ Statistics Page
elif menu == "Statistics":
    st.header("📊 Library Statistics")
    
    total = len(st.session_state.books)
    st.metric("Total Books", total)

    authors = len(set([b["author"] for b in st.session_state.books]))
    st.metric("Unique Authors", authors)
