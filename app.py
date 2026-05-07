import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

from database import Database

# Initialize database
db = Database()

# List of districts and agencies for forms
DISTRICTS = ['Kuala Terengganu', 'Kuala Nerus', 'Besut', 'Setiu', 'Hulu Terengganu', 'Dungun', 'Kemaman', 'Marang']
AGENCIES = ['JKR', 'JABATAN AIR', 'KKM', 'MITI', 'JPS', 'KPM', 'PBT', 'KBS', 'KETENGAH', 'JPN', 'TRDI']
STATUS_LIST = ['Perancangan', 'Tender Dibuka', 'Dalam Pembinaan', 'Siap 25%', 'Siap 50%', 'Siap 75%', 'Siap 90%', 'Siap 100%', 'Lewat']

# ---------------------------
# SISTEM LOGIN
# ---------------------------
def init_auth():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    if not st.session_state.logged_in:
        st.set_page_config(
            page_title="SPIKE-T | Login",
            page_icon="🏗️",
            layout="centered"
        )
        st.title("🏗️ SPIKE-T")
        st.markdown("### Sistem Pemantauan Projek Bersepadu Terengganu")
        st.divider()
        
        with st.form("login_form"):
            st.subheader("🔐 Login")
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            
            if submitted:
                user_df = db.get_user(username)
                if len(user_df) > 0:
                    if password == user_df.iloc[0]['password']:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.session_state.name = user_df.iloc[0]['name']
                        st.session_state.role = user_df.iloc[0]['role']
                        st.session_state.agency = user_df.iloc[0]['agency']
                        st.rerun()
                    else:
                        st.error("Password salah!")
                else:
                    st.error("Username tidak dijumpai!")
        st.stop()
    
    st.set_page_config(
        page_title="SPIKE-T | Dashboard",
        page_icon="🏗️",
        layout="wide"
    )

# ---------------------------
# MAIN APP
# ---------------------------
init_auth()

# Sidebar navigation
with st.sidebar:
    st.markdown("## 🏗️ SPIKE-T")
    st.markdown("*Sistem Pemantauan Projek Bersepadu Terengganu*")
    st.divider()
    
    # Navigation menu based on role
    if st.session_state.get('role') == 'admin':
        page = st.radio(
            "📌 Navigasi",
            ["🏠 Dashboard", "📋 Senarai Projek", "➕ Tambah Projek", "✏️ Edit Projek", 
             "🗺️ Peta Impak", "📊 Laporan", "📈 Kemaskini Progress", "👥 Pengurusan Pengguna", "⚙️ Profil"]
        )
    elif st.session_state.get('role') == 'jabatan':
        page = st.radio(
            "📌 Navigasi",
            ["🏠 Dashboard", "📋 Senarai Projek", "🗺️ Peta Impak", "📊 Laporan", "📈 Kemaskini Progress", "⚙️ Profil"]
        )
    else:
        page = st.radio(
            "📌 Navigasi",
            ["🏠 Dashboard", "📋 Senarai Projek", "🗺️ Peta Impak", "📊 Laporan", "⚙️ Profil"]
        )
    
    st.divider()
    st.write(f"👤 **{st.session_state.get('name', '')}**")
    st.write(f"🏢 {st.session_state.get('agency', '')}")
    st.write(f"⭐ Role: {st.session_state.get('role', '')}")
    
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()
    
    st.caption(f"📅 {datetime.now().strftime('%d/%m/%Y')}")
    st.caption("© 2026 TRDI")

# ============================================================
# PAGE: DASHBOARD (dengan Storytelling)
# ============================================================
if page == "🏠 Dashboard":
    st.title("🏗️ SPIKE-T Dashboard")
    st.markdown("### Pemantauan Projek Pembangunan Terengganu")
    
    # STORYTELLING SECTION
    st.markdown("---")
    st.markdown("## 📖 Storytelling: 100 Hari Pentadbiran")
    st.markdown("*Berdasarkan ucapan Dato' Mohd Azmi Mohamad Daham, Setiausaha Kerajaan Negeri Terengganu*")
    st.markdown("---")
    
    # Bab 1
    with st.expander("🎭 Bab 1: Watak & Konflik Awal", expanded=False):
        st.markdown("""
        **Watak Utama:**  
        Dato' Mohd Azmi Mohamad Daham – Setiausaha Kerajaan Negeri Terengganu.
        
        **Konflik Awal:**  
        Pada 100 hari pentadbiran, beliau terima laporan mengejutkan:
        
        > **Hanya 15.70%** daripada peruntukan **RM1.84 BILION** RMK-13 berjaya dibelanjakan.
        
        **Masalah dikenal pasti:**
        - ❌ Kekangan teknikal antara agensi
        - ❌ Pertindihan projek Kerajaan Negeri dan Persekutuan  
        - ❌ Budaya kerja "silo" dalam pentadbiran
        """)
    
    # Bab 2
    with st.expander("⚠️ Bab 2: Puncak Masalah", expanded=False):
        st.markdown("""
        Dalam ucapannya, beliau menyatakan:
        
        > *"Perkara ini menunjukkan masih terdapat kekangan yang perlu ditangani segera."*
        
        > *"Budaya kerja secara silo tidak boleh lagi diteruskan."*
        
        > *"Setiap ringgit adalah amanah."*
        
        **Soalan kepada semua ketua jabatan:**  
        *"Kenapa kita tidak tahu projek siapa sedang jalan? Kenapa tiada satu tempat untuk melihat semuanya?"*
        """)
    
    # Bab 3
    with st.expander("💡 Bab 3: Pencerahan", expanded=False):
        st.markdown("""
        > *"Kita perlukan satu sistem pemantauan projek yang boleh dilihat oleh semua agensi – negeri dan Persekutuan – secara masa nyata."*
        
        **Maka lahirlah:**  
        ### ✨ **SPIKE-T** ✨  
        *Sistem Pemantauan Projek Bersepadu Terengganu*
        """)
    
    # Bab 4
    with st.expander("🚀 Bab 4: Visi SPIKE-T", expanded=False):
        visi_data = {
            "Prinsip dalam Ucapan": [
                "Pembangunan tersusun & berimpak tinggi",
                "Tiada pertindihan projek",
                "Kerja bukan silo",
                "Setiap ringgit adalah amanah",
                "Projek kos rendah & siap cepat"
            ],
            "Fungsi dalam SPIKE-T": [
                "Papan pemuka projek mengikut lokasi & status",
                "Sistem pengesanan duplikasi antara agensi",
                "Platform kolaborasi digital untuk semua jabatan",
                "Laporan kewangan harian & transparensi penuh",
                "Penanda khas untuk projek quick-win"
            ]
        }
        visi_df = pd.DataFrame(visi_data)
        st.table(visi_df)
    
    # Bab 5
    with st.expander("✅ Bab 5: Penutup & Amanah", expanded=False):
        st.markdown("""
        > *"Kita tidak mahu projek yang telah diluluskan akhirnya gagal dilaksanakan. Setiap ringgit adalah amanah dan mesti diterjemahkan kepada hasil yang nyata untuk rakyat."*
        
        **Maka, 100 hari pentadbiran bukan sekadar sambutan.**  
        Ia detik kelahiran **SPIKE-T** – sistem yang memastikan setiap projek berjalan, tidak bertindih, dan rakyat benar-benar merasa manfaatnya.
        """)
    
    st.success("🏷️ **Tagline Rasmi SPIKE-T:** *Satu Negeri, Satu Paparan, Tiada Lagi Projek Tersadai.*")
    st.markdown("---")
    
    # Get data
    if st.session_state.get('role') in ['admin', 'jabatan']:
        projects_df = db.get_all_projects(st.session_state.get('agency'))
    else:
        projects_df = db.get_all_projects()
    
    # Statistics
    stats = db.get_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📊 Jumlah Projek", stats['total_projects'])
    with col2:
        st.metric("💰 Peruntukan", f"RM{stats['total_allocation']:.1f} Juta")
    with col3:
        st.metric("💵 Perbelanjaan", f"RM{stats['total_expenditure']:.1f} Juta")
    with col4:
        st.metric("📈 Penyerapan", f"{stats['absorption_rate']:.1f}%")
    
    st.divider()
    
    if len(projects_df) > 0:
        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(projects_df.head(20), x='name', y='progress', title='20 Projek Teratas (Progress)',
                         color='status', text='progress', height=500)
            fig.update_traces(texttemplate='%{text:.0f}%', textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            status_counts = projects_df['status'].value_counts()
            fig_pie = px.pie(values=status_counts.values, names=status_counts.index, title='Taburan Status Projek', height=500)
            st.plotly_chart(fig_pie, use_container_width=True)
        
        delayed_df = db.get_delayed_projects()
        if len(delayed_df) > 0:
            st.error(f"⚠️ AMARAN: {len(delayed_df)} projek telah melebihi tarikh siap!")
            st.dataframe(delayed_df[['project_id', 'name', 'location', 'progress', 'end_date']], use_container_width=True)

# ============================================================
# PAGE: SENARAI PROJEK (READ dengan Pagination & Delete)
# ============================================================
elif page == "📋 Senarai Projek":
    st.title("📋 Senarai Projek Pembangunan")
    
    if st.session_state.get('role') in ['admin', 'jabatan']:
        projects_df = db.get_all_projects(st.session_state.get('agency'))
    else:
        projects_df = db.get_all_projects()
    
    if len(projects_df) > 0:
        # Filters
        st.markdown("#### 🔍 Tapisan")
        col1, col2, col3 = st.columns(3)
        with col1:
            status_filter = st.selectbox("Status", ["Semua"] + sorted(projects_df['status'].unique().tolist()))
        with col2:
            district_filter = st.selectbox("Daerah", ["Semua"] + sorted(projects_df['district'].unique().tolist()))
        with col3:
            agency_filter = st.selectbox("Agensi", ["Semua"] + sorted(projects_df['agency'].unique().tolist()))
        
        # Apply filters
        filtered_df = projects_df.copy()
        if status_filter != "Semua":
            filtered_df = filtered_df[filtered_df['status'] == status_filter]
        if district_filter != "Semua":
            filtered_df = filtered_df[filtered_df['district'] == district_filter]
        if agency_filter != "Semua":
            filtered_df = filtered_df[filtered_df['agency'] == agency_filter]
        
        # Summary
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Jumlah Projek", len(filtered_df))
        with col2:
            st.metric("Jumlah Peruntukan", f"RM{filtered_df['allocation'].sum():.1f} Juta")
        with col3:
            st.metric("Purata Progress", f"{filtered_df['progress'].mean():.1f}%")
        
        st.markdown("---")
        
        # Pagination
        rows_per_page = st.selectbox("Baris setiap halaman:", [10, 20, 50, 100], index=1)
        total_rows = len(filtered_df)
        total_pages = (total_rows // rows_per_page) + (1 if total_rows % rows_per_page > 0 else 0)
        
        if 'current_page' not in st.session_state:
            st.session_state.current_page = 1
        
        # Pagination controls
        col1, col2, col3, col4, col5 = st.columns([1, 1, 2, 1, 1])
        with col1:
            if st.button("⏮️ First", disabled=(st.session_state.current_page == 1)):
                st.session_state.current_page = 1
                st.rerun()
        with col2:
            if st.button("◀️ Prev", disabled=(st.session_state.current_page == 1)):
                st.session_state.current_page -= 1
                st.rerun()
        with col3:
            st.markdown(f"<div style='text-align: center;'>Halaman {st.session_state.current_page} / {total_pages}</div>", unsafe_allow_html=True)
        with col4:
            if st.button("Next ▶️", disabled=(st.session_state.current_page == total_pages)):
                st.session_state.current_page += 1
                st.rerun()
        with col5:
            if st.button("Last ⏭️", disabled=(st.session_state.current_page == total_pages)):
                st.session_state.current_page = total_pages
                st.rerun()
        
        # Display current page
        start_idx = (st.session_state.current_page - 1) * rows_per_page
        end_idx = min(start_idx + rows_per_page, total_rows)
        page_df = filtered_df.iloc[start_idx:end_idx].copy()
        
        # Display with delete button for admin
        for idx, row in page_df.iterrows():
            cols = st.columns([2, 4, 2, 2, 2, 2, 2, 1])
            with cols[0]:
                st.write(row['project_id'])
            with cols[1]:
                st.write(row['name'][:40])
            with cols[2]:
                st.write(row['location'])
            with cols[3]:
                st.write(row['status'])
            with cols[4]:
                st.write(f"RM{row['allocation']:.1f}J")
            with cols[5]:
                st.write(f"{row['progress']:.0f}%")
            with cols[6]:
                st.write(row['agency'])
            with cols[7]:
                if st.session_state.get('role') == 'admin':
                    if st.button("🗑️", key=f"del_{row['project_id']}"):
                        if db.delete_project(row['project_id']):
                            st.success(f"Projek {row['project_id']} dipadam")
                            st.rerun()
        
        st.caption(f"Menunjukkan {start_idx + 1} - {end_idx} daripada {total_rows} projek")
    else:
        st.info("Tiada data projek")

# ============================================================
# PAGE: TAMBAH PROJEK (CREATE)
# ============================================================
elif page == "➕ Tambah Projek" and st.session_state.get('role') == 'admin':
    st.title("➕ Tambah Projek Baru")
    
    with st.form("tambah_projek_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            # Get next project ID
            existing_projects = db.get_all_projects()
            next_id_num = len(existing_projects) + 1
            project_id = st.text_input("ID Projek", value=f"TER-{next_id_num:03d}")
            name = st.text_input("Nama Projek *")
            location = st.selectbox("Lokasi/Daerah *", DISTRICTS)
            agency = st.selectbox("Agensi *", AGENCIES)
        
        with col2:
            allocation = st.number_input("Peruntukan (RM Juta) *", min_value=1.0, max_value=1000.0, value=10.0)
            start_date = st.date_input("Tarikh Mula")
            end_date = st.date_input("Tarikh Tamat")
            status = st.selectbox("Status", STATUS_LIST)
        
        remark = st.text_area("Catatan (optional)")
        
        submitted = st.form_submit_button("💾 Simpan Projek", use_container_width=True)
        
        if submitted:
            if not name or not location or not agency:
                st.error("Sila lengkapkan semua field bertanda *")
            else:
                success = db.add_project(
                    project_id, name, location, location, status,
                    allocation, 0.0, 0.0, 
                    start_date.strftime('%Y-%m-%d'), 
                    end_date.strftime('%Y-%m-%d'), 
                    agency
                )
                if success:
                    st.success(f"✅ Projek {project_id} berjaya ditambah!")
                    st.balloons()
                else:
                    st.error(f"❌ Gagal menambah projek. ID mungkin sudah wujud.")

# ============================================================
# PAGE: EDIT PROJEK (UPDATE)
# ============================================================
elif page == "✏️ Edit Projek" and st.session_state.get('role') == 'admin':
    st.title("✏️ Edit Maklumat Projek")
    
    projects_df = db.get_all_projects()
    if len(projects_df) > 0:
        project_options = {row['project_id']: f"{row['project_id']} - {row['name']}" for _, row in projects_df.iterrows()}
        selected_display = st.selectbox("Pilih Projek", list(project_options.values()))
        selected_project = selected_display.split(" - ")[0]
        
        project_df = db.get_project(selected_project)
        if len(project_df) > 0:
            project = project_df.iloc[0]
            
            with st.form("edit_projek_form"):
                col1, col2 = st.columns(2)
                
                with col1:
                    name = st.text_input("Nama Projek", project['name'])
                    location = st.selectbox("Lokasi", DISTRICTS, index=DISTRICTS.index(project['location']) if project['location'] in DISTRICTS else 0)
                    agency = st.selectbox("Agensi", AGENCIES, index=AGENCIES.index(project['agency']) if project['agency'] in AGENCIES else 0)
                
                with col2:
                    allocation = st.number_input("Peruntukan (RM Juta)", min_value=1.0, value=float(project['allocation']))
                    start_date = st.date_input("Tarikh Mula", datetime.strptime(project['start_date'], '%Y-%m-%d').date() if project['start_date'] else datetime.now())
                    end_date = st.date_input("Tarikh Tamat", datetime.strptime(project['end_date'], '%Y-%m-%d').date() if project['end_date'] else datetime.now())
                    status = st.selectbox("Status", STATUS_LIST, index=STATUS_LIST.index(project['status']) if project['status'] in STATUS_LIST else 0)
                
                submitted = st.form_submit_button("💾 Simpan Perubahan", use_container_width=True)
                
                if submitted:
                    success = db.update_project(
                        selected_project, name, location, location, status,
                        allocation, start_date.strftime('%Y-%m-%d'), 
                        end_date.strftime('%Y-%m-%d'), agency
                    )
                    if success:
                        st.success(f"✅ Projek {selected_project} berjaya dikemaskini!")
                        st.rerun()
                    else:
                        st.error("❌ Gagal mengemaskini projek")
    else:
        st.info("Tiada projek untuk diedit")

# ============================================================
# PAGE: KEMASKINI PROGRESS (UPDATE Progress)
# ============================================================
elif page == "📈 Kemaskini Progress" and st.session_state.get('role') in ['admin', 'jabatan']:
    st.title("📈 Kemaskini Progress Projek")
    
    if st.session_state.get('role') == 'admin':
        projects_df = db.get_all_projects()
    else:
        projects_df = db.get_all_projects(st.session_state.get('agency'))
    
    if len(projects_df) > 0:
        project_options = {row['project_id']: f"{row['project_id']} - {row['name']} [{row['progress']:.0f}%]" for _, row in projects_df.iterrows()}
        selected_display = st.selectbox("Pilih Projek", list(project_options.values()))
        selected_project = selected_display.split(" - ")[0]
        
        project_df = db.get_project(selected_project)
        if len(project_df) > 0:
            project = project_df.iloc[0]
            
            st.write(f"**Projek:** {project['name']}")
            st.write(f"**Lokasi:** {project['location']}")
            st.write(f"**Progress Semasa:** {project['progress']:.0f}%")
            st.write(f"**Perbelanjaan Semasa:** RM{project['expenditure']:.1f} Juta")
            st.write(f"**Tarikh Tamat:** {project['end_date']}")
            
            col1, col2 = st.columns(2)
            with col1:
                new_progress = st.slider("Progress Baru (%)", 0, 100, int(project['progress']))
            with col2:
                new_expenditure = st.number_input("Perbelanjaan (RM Juta)", min_value=0.0, value=float(project['expenditure']))
            
            remark = st.text_area("Catatan / Remark")
            
            if st.button("💾 Simpan Kemaskini", use_container_width=True):
                success = db.update_project_progress(selected_project, new_progress, new_expenditure, remark, st.session_state.username)
                if success:
                    st.success("✅ Kemaskini berjaya disimpan!")
                    st.balloons()
                    
                    # Check if delayed
                    if new_progress < 100 and project['end_date'] < datetime.now().strftime('%Y-%m-%d'):
                        st.warning("⚠️ Projek ini masih lewat!")
                    
                    # Show update history
                    st.subheader("📜 Sejarah Kemaskini")
                    history_df = db.get_project_updates(selected_project)
                    if len(history_df) > 0:
                        st.dataframe(history_df[['progress', 'expenditure', 'remark', 'updated_by', 'updated_at']].head(10), use_container_width=True)
                else:
                    st.error("❌ Gagal menyimpan kemaskini")
    else:
        st.info("Tiada projek di bawah agensi anda")

# ============================================================
# PAGE: PETA IMPAK
# ============================================================
elif page == "🗺️ Peta Impak":
    st.title("🗺️ Peta Impak Projek")
    
    projects_df = db.get_all_projects()
    
    if len(projects_df) > 0:
        coords = {
            'Kuala Terengganu': (5.330, 103.140),
            'Kuala Nerus': (5.400, 103.080),
            'Besut': (5.720, 102.550),
            'Setiu': (5.580, 102.650),
            'Hulu Terengganu': (5.200, 102.950),
            'Dungun': (4.750, 103.420),
            'Kemaman': (4.230, 103.190),
            'Marang': (5.200, 103.200)
        }
        
        district_data = projects_df.groupby('district').agg({
            'project_id': 'count',
            'allocation': 'sum',
            'progress': 'mean'
        }).reset_index()
        district_data.columns = ['Daerah', 'Jumlah Projek', 'Nilai (RM Juta)', 'Progress (%)']
        district_data['Lat'] = district_data['Daerah'].map(lambda x: coords.get(x, (0,0))[0])
        district_data['Lon'] = district_data['Daerah'].map(lambda x: coords.get(x, (0,0))[1])
        district_data = district_data[district_data['Lat'] != 0]
        
        fig = px.scatter_mapbox(district_data, lat="Lat", lon="Lon", size="Jumlah Projek",
                                color="Progress (%)", hover_name="Daerah", zoom=8, height=600,
                                title="Taburan Projek di Terengganu",
                                color_continuous_scale="RdYlGn")
        fig.update_layout(mapbox_style="open-street-map")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(district_data, use_container_width=True)
    else:
        st.info("Tiada data projek")

# ============================================================
# PAGE: LAPORAN
# ============================================================
elif page == "📊 Laporan":
    st.title("📊 Laporan Kewangan & Prestasi")
    
    projects_df = db.get_all_projects()
    
    if len(projects_df) > 0:
        # Monthly trend
        months = ['Okt 2025', 'Nov 2025', 'Dis 2025', 'Jan 2026', 'Feb 2026', 'Mac 2026']
        expenditure = [25, 32, 28, 45, 52, 38]
        target = [40, 45, 50, 55, 60, 50]
        df_trend = pd.DataFrame({'Bulan': months, 'Perbelanjaan Sebenar': expenditure, 'Target': target})
        
        fig = px.line(df_trend, x='Bulan', y=['Perbelanjaan Sebenar', 'Target'], markers=True,
                      title='Trend Perbelanjaan Bulanan vs Target')
        st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            sector_data = projects_df.groupby('agency')['expenditure'].sum().reset_index()
            fig_pie = px.pie(sector_data, values='expenditure', names='agency', title='Perbelanjaan Mengikut Agensi')
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            district_progress = projects_df.groupby('district')['progress'].mean().reset_index()
            fig_bar = px.bar(district_progress, x='district', y='progress', title='Purata Progress Mengikut Daerah')
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Statistics table
        st.subheader("📋 Ringkasan Statistik")
        stats = db.get_statistics()
        stats_df = pd.DataFrame([
            {"Metric": "Jumlah Projek", "Value": stats['total_projects']},
            {"Metric": "Jumlah Peruntukan", "Value": f"RM{stats['total_allocation']:.1f} Juta"},
            {"Metric": "Jumlah Perbelanjaan", "Value": f"RM{stats['total_expenditure']:.1f} Juta"},
            {"Metric": "Kadar Penyerapan", "Value": f"{stats['absorption_rate']:.1f}%"},
            {"Metric": "Projek Siap", "Value": stats['completed_projects']},
            {"Metric": "Projek Lewat", "Value": stats['delayed_projects']},
        ])
        st.dataframe(stats_df, use_container_width=True, hide_index=True)
    else:
        st.info("Tiada data untuk laporan")

# ============================================================
# PAGE: PENGURUSAN PENGGUNA (CRUD untuk Users)
# ============================================================
elif page == "👥 Pengurusan Pengguna" and st.session_state.get('role') == 'admin':
    st.title("👥 Pengurusan Pengguna")
    
    # Tab for different operations
    tab1, tab2, tab3 = st.tabs(["📋 Senarai Pengguna", "➕ Tambah Pengguna", "✏️ Edit/Delete Pengguna"])
    
    # TAB 1: List Users
    with tab1:
        st.subheader("Senarai Pengguna Berdaftar")
        users_df = db.get_all_users()
        if len(users_df) > 0:
            st.dataframe(users_df[['username', 'name', 'email', 'role', 'agency', 'created_at']], use_container_width=True, hide_index=True)
        else:
            st.info("Tiada pengguna")
    
    # TAB 2: Add User
    with tab2:
        st.subheader("Tambah Pengguna Baru")
        with st.form("add_user_form"):
            col1, col2 = st.columns(2)
            with col1:
                username = st.text_input("Username *")
                name = st.text_input("Nama Penuh *")
                password = st.text_input("Password *", type="password")
            with col2:
                email = st.text_input("Email *")
                role = st.selectbox("Role", ["admin", "jabatan", "papar_sahaja"])
                agency = st.text_input("Agensi (JKR, KKM, JPS, dll)")
            
            submitted = st.form_submit_button("➕ Tambah Pengguna", use_container_width=True)
            
            if submitted:
                if not username or not name or not password or not email:
                    st.error("Sila lengkapkan semua field bertanda *")
                else:
                    success = db.add_user(username, name, password, email, role, agency)
                    if success:
                        st.success(f"✅ Pengguna {username} berjaya ditambah!")
                        st.rerun()
                    else:
                        st.error(f"❌ Username {username} mungkin sudah wujud")
    
    # TAB 3: Edit/Delete User
    with tab3:
        st.subheader("Edit atau Padam Pengguna")
        
        users_df = db.get_all_users()
        if len(users_df) > 0:
            user_options = {row['username']: f"{row['username']} - {row['name']}" for _, row in users_df.iterrows()}
            selected_user = st.selectbox("Pilih Pengguna", list(user_options.keys()), format_func=lambda x: user_options[x])
            
            user_df = db.get_user(selected_user)
            if len(user_df) > 0:
                user = user_df.iloc[0]
                
                col1, col2 = st.columns(2)
                
                with col1:
                    edit_name = st.text_input("Nama", user['name'])
                    edit_email = st.text_input("Email", user['email'])
                
                with col2:
                    edit_role = st.selectbox("Role", ["admin", "jabatan", "papar_sahaja"], index=["admin", "jabatan", "papar_sahaja"].index(user['role']))
                    edit_agency = st.text_input("Agensi", user['agency'])
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("💾 Simpan Perubahan", use_container_width=True):
                        success = db.update_user(selected_user, edit_name, edit_email, edit_role, edit_agency)
                        if success:
                            st.success("✅ Pengguna dikemaskini!")
                            st.rerun()
                        else:
                            st.error("❌ Gagal mengemaskini")
                
                with col2:
                    if st.button("🔑 Reset Password", use_container_width=True):
                        new_password = st.text_input("Password Baru", type="password", key="new_pw")
                        if new_password:
                            if db.update_user_password(selected_user, new_password):
                                st.success("✅ Password telah direset!")
                
                with col3:
                    if selected_user != "admin":  # Prevent deleting admin
                        if st.button("🗑️ Padam Pengguna", use_container_width=True):
                            if db.delete_user(selected_user):
                                st.success(f"✅ Pengguna {selected_user} dipadam!")
                                st.rerun()
                            else:
                                st.error("❌ Gagal memadam")
                    else:
                        st.warning("⚠️ Pengguna admin tidak boleh dipadam")
        else:
            st.info("Tiada pengguna")

# ============================================================
# PAGE: PROFIL
# ============================================================
elif page == "⚙️ Profil":
    st.title("⚙️ Profil Saya")
    
    user_df = db.get_user(st.session_state.username)
    if len(user_df) > 0:
        user = user_df.iloc[0]
        
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Username:** {user['username']}")
            st.write(f"**Nama:** {user['name']}")
            st.write(f"**Email:** {user['email']}")
        with col2:
            st.write(f"**Role:** {user['role']}")
            st.write(f"**Agensi:** {user['agency']}")
            st.write(f"**Tarikh Daftar:** {user['created_at']}")
        
        st.divider()
        
        with st.expander("🔑 Tukar Password"):
            with st.form("change_password"):
                old_password = st.text_input("Password Lama", type="password")
                new_password = st.text_input("Password Baru", type="password")
                confirm_password = st.text_input("Confirm Password Baru", type="password")
                
                if st.form_submit_button("Tukar Password"):
                    if old_password != user['password']:
                        st.error("Password lama salah!")
                    elif new_password != confirm_password:
                        st.error("Password baru tidak sama!")
                    elif len(new_password) < 4:
                        st.error("Password baru minimum 4 aksara")
                    else:
                        if db.update_user_password(st.session_state.username, new_password):
                            st.success("✅ Password berjaya ditukar!")

# Footer
st.divider()
st.markdown("""
<div style="text-align: center;">
    <p><strong>TRDI | Terengganu</strong></p>
    <p><em>SPIKE-T: Satu Negeri, Satu Paparan, Tiada Lagi Projek Tersadai.</em></p>
    <p>© 2026 Hak Cipta Terpelihara</p>
</div>
""", unsafe_allow_html=True)