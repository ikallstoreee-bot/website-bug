import streamlit as st
import time

# =====================================================
# KONFIGURASI HALAMAN
# =====================================================
st.set_page_config(
    page_title="APK Bug Store",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CSS + ANIMASI + AUDIO (SEMUA DI DALAM PYTHON)
# =====================================================
st.markdown("""
<style>
    /* ===== BACKGROUND HITAM + PARTIKEL MATRIX ===== */
    .stApp {
        background: radial-gradient(circle at 20% 20%, #0a0a0a 0%, #000000 70%);
        color: #e0e0e0;
        overflow-x: hidden;
    }

    /* Partikel matrix efek */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background-image:
            radial-gradient(2px 2px at 20px 30px, #00ff88, transparent),
            radial-gradient(2px 2px at 40px 70px, #00ffaa, transparent),
            radial-gradient(1px 1px at 90px 40px, #00ffcc, transparent),
            radial-gradient(1px 1px at 130px 80px, #00ff88, transparent),
            radial-gradient(2px 2px at 160px 120px, #00ffaa, transparent),
            radial-gradient(1px 1px at 200px 50px, #00ffcc, transparent),
            radial-gradient(2px 2px at 250px 90px, #00ff88, transparent),
            radial-gradient(1px 1px at 300px 140px, #00ffaa, transparent);
        background-repeat: repeat;
        background-size: 350px 200px;
        animation: particleMove 20s linear infinite;
        opacity: 0.25;
        pointer-events: none;
        z-index: 0;
    }

    @keyframes particleMove {
        0%   { transform: translateY(0); }
        100% { transform: translateY(200px); }
    }

    /* Overlay gradient bergerak */
    .stApp::after {
        content: "";
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background: linear-gradient(135deg, rgba(0,255,136,0.05) 0%, rgba(0,0,0,0) 40%, rgba(0,255,170,0.05) 100%);
        animation: gradientShift 8s ease-in-out infinite alternate;
        pointer-events: none;
        z-index: 0;
    }

    @keyframes gradientShift {
        0%   { opacity: 0.3; }
        100% { opacity: 0.8; }
    }

    /* Konten di atas background */
    .block-container {
        position: relative;
        z-index: 2;
        padding-top: 2rem;
    }

    /* Judul neon glow */
    h1, h2, h3 {
        color: #00ffaa !important;
        text-shadow: 0 0 10px #00ff88, 0 0 20px #00ff88, 0 0 30px #00ffaa;
        animation: glowPulse 2s ease-in-out infinite alternate;
    }

    @keyframes glowPulse {
        from { text-shadow: 0 0 8px #00ff88, 0 0 15px #00ff88; }
        to   { text-shadow: 0 0 15px #00ffaa, 0 0 30px #00ffaa, 0 0 45px #00ffcc; }
    }

    /* Input box */
    .stTextInput > div > div > input {
        background-color: rgba(20, 20, 20, 0.85) !important;
        color: #00ffaa !important;
        border: 1px solid #00ff88 !important;
        border-radius: 8px !important;
    }

    /* Tombol */
    .stButton > button {
        background: linear-gradient(135deg, #00ff88 0%, #00aa55 100%) !important;
        color: #000 !important;
        font-weight: bold !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 1.2rem !important;
        box-shadow: 0 0 15px rgba(0,255,136,0.6);
        transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 25px rgba(0,255,136,1);
    }

    /* Card produk */
    .product-card {
        background: rgba(15, 15, 15, 0.9);
        border: 1px solid #00ff88;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 0 15px rgba(0,255,136,0.3);
        transition: all 0.3s ease;
    }
    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 30px rgba(0,255,136,0.8);
        border-color: #00ffaa;
    }
    .price-tag {
        color: #00ffaa;
        font-size: 1.3rem;
        font-weight: bold;
        text-shadow: 0 0 8px #00ff88;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: rgba(0, 0, 0, 0.95);
        border-right: 1px solid #00ff88;
    }

    /* Link WA */
    a {
        color: #00ffaa !important;
        text-decoration: none;
    }
    a:hover { color: #00ffcc !important; }
</style>

<!-- ===== BACKSOUND OTOMATIS ===== -->
<!-- Menggunakan URL audio publik; ganti src jika perlu -->
<audio autoplay loop id="bgmusic" style="display:none;">
    <source src="https://cdn.pixabay.com/download/audio/2022/03/15/audio_2b7f3c1c5e.mp3?filename=dark-technology-11300.mp3" type="audio/mpeg">
</audio>
<script>
    // Coba autoplay setelah interaksi pertama (kebijakan browser)
    document.addEventListener('click', function () {
        var a = document.getElementById('bgmusic');
        if (a && a.paused) { a.play(); }
    }, { once: true });
    document.addEventListener('keydown', function () {
        var a = document.getElementById('bgmusic');
        if (a && a.paused) { a.play(); }
    }, { once: true });
</script>
""", unsafe_allow_html=True)


# =====================================================
# DATA PRODUK
# =====================================================
PRODUCTS = [
    {"nama": "APK BUG HIGH",           "harga": 99999},
    {"nama": "APK BUG MIYABI",         "harga": 99999},
    {"nama": "APK BUG INFERNA",        "harga": 99999},
    {"nama": "APK BUG ALLZ",           "harga": 99999},
    {"nama": "APK BUG X-XOX",          "harga": 99999},
    {"nama": "APK BUG AVENTADOR",      "harga": 999999},
    {"nama": "APK BUG VILLAIN CRASH",  "harga": 999999},
    {"nama": "APK BUG SYAM X RATT",    "harga": 999999},
]

WA_NUMBER = "6288388184297"
WA_LINK   = f"https://wa.me/{WA_NUMBER}"


def format_rupiah(n: int) -> str:
    return f"Rp {n:,.0f}".replace(",", ".")


# =====================================================
# SESSION STATE
# =====================================================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# =====================================================
# HALAMAN LOGIN
# =====================================================
def halaman_login():
    st.markdown("<h1 style='text-align:center;'>🔥 APK BUG STORE 🔥</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#00ffaa;'>Login untuk masuk ke dashboard</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        with st.form("login_form"):
            username = st.text_input("👤 Username", placeholder="Masukkan username")
            password = st.text_input("🔒 Password", type="password", placeholder="Masukkan password")
            submit = st.form_submit_button("🚀 LOGIN")

            if submit:
                # Ganti kredensial sesuai keinginan
                if username == "admin" and password == "admin123":
                    st.session_state.logged_in = True
                    st.session_state.page = "Dashboard"
                    st.success("✅ Login berhasil!")
                    time.sleep(0.7)
                    st.rerun()
                else:
                    st.error("❌ Username atau password salah!")

        st.markdown(
            f"<p style='text-align:center;margin-top:20px;'>Belum punya akses? "
            f"<a href='{WA_LINK}' target='_blank'>Hubungi Admin WA</a></p>",
            unsafe_allow_html=True
        )


# =====================================================
# HALAMAN DASHBOARD
# =====================================================
def halaman_dashboard():
    st.markdown(f"<h1>👋 Selamat Datang, <span style='color:#00ffaa;'>Admin</span>!</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#00ffaa;'>Ini adalah halaman dashboard utama.</p>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("🛒 Total Produk", len(PRODUCTS))
    c2.metric("💰 Produk Termurah", format_rupiah(99999))
    c3.metric("👑 Produk Termahal", format_rupiah(999999))

    st.markdown("---")
    st.markdown(
        f"""
        <div class="product-card" style="text-align:center;">
            <h3>Butuh bantuan atau order?</h3>
            <p>Klik tombol di bawah untuk chat Admin via WhatsApp.</p>
            <a href="{WA_LINK}" target="_blank">
                <button style="background:linear-gradient(135deg,#25D366,#128C7E);
                               color:white;border:none;padding:12px 25px;
                               border-radius:10px;font-weight:bold;font-size:1rem;
                               cursor:pointer;box-shadow:0 0 15px rgba(37,211,102,0.7);">
                    💬 Contact Admin (WhatsApp)
                </button>
            </a>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# HALAMAN HARGA
# =====================================================
def halaman_harga():
    st.markdown("<h1>📋 Daftar Harga APK Bug</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#00ffaa;'>Pilih paket sesuai kebutuhanmu 🔥</p>", unsafe_allow_html=True)

    # Tampilan Card
    for p in PRODUCTS:
        st.markdown(
            f"""
            <div class="product-card">
                <h3 style="margin:0;">🔥 {p['nama']}</h3>
                <p class="price-tag">{format_rupiah(p['harga'])}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")
    st.markdown("<h3>📊 Tabel Ringkasan</h3>", unsafe_allow_html=True)

    table_data = [{"Produk": p["nama"], "Harga": format_rupiah(p["harga"])} for p in PRODUCTS]
    st.table(table_data)

    st.markdown("---")
    st.markdown(
        f"""
        <div style="text-align:center;padding:20px;">
            <a href="{WA_LINK}" target="_blank">
                <button style="background:linear-gradient(135deg,#25D366,#128C7E);
                               color:white;border:none;padding:14px 30px;
                               border-radius:12px;font-weight:bold;font-size:1.1rem;
                               cursor:pointer;box-shadow:0 0 20px rgba(37,211,102,0.8);">
                    🛒 Order Sekarang via WhatsApp
                </button>
            </a>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# HALAMAN CONTACT ADMIN
# =====================================================
def halaman_contact():
    st.markdown("<h1>📞 Contact Admin</h1>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="product-card" style="text-align:center;">
            <h3>Hubungi Admin</h3>
            <p>Nomor WhatsApp: <b style="color:#00ffaa;">+{WA_NUMBER}</b></p>
            <p>Klik tombol di bawah untuk langsung chat:</p>
            <a href="{WA_LINK}" target="_blank">
                <button style="background:linear-gradient(135deg,#25D366,#128C7E);
                               color:white;border:none;padding:14px 30px;
                               border-radius:12px;font-weight:bold;font-size:1.1rem;
                               cursor:pointer;box-shadow:0 0 20px rgba(37,211,102,0.8);">
                    💬 Chat via WhatsApp
                </button>
            </a>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.markdown(
        f"<p style='text-align:center;color:#888;'>Atau salin link: "
        f"<a href='{WA_LINK}' target='_blank'>{WA_LINK}</a></p>",
        unsafe_allow_html=True
    )


# =====================================================
# ROUTING UTAMA
# =====================================================
if not st.session_state.logged_in:
    halaman_login()
else:
    # Sidebar navigasi
    with st.sidebar:
        st.markdown("<h2 style='color:#00ffaa;'>🎮 MENU</h2>", unsafe_allow_html=True)
        menu = st.radio(
            "Navigasi",
            ["Dashboard", "Harga", "Contact Admin"],
            index=["Dashboard", "Harga", "Contact Admin"].index(st.session_state.page)
        )
        st.session_state.page = menu

        st.markdown("---")
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.page = "Dashboard"
            st.rerun()

        st.markdown(
            "<p style='color:#555;font-size:0.8rem;margin-top:40px;'>© 2025 APK Bug Store</p>",
            unsafe_allow_html=True
        )

    # Render halaman sesuai menu
    if st.session_state.page == "Dashboard":
        halaman_dashboard()
    elif st.session_state.page == "Harga":
        halaman_harga()
    elif st.session_state.page == "Contact Admin":
        halaman_contact()
