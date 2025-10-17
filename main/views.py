from django.shortcuts import render
from django.http import HttpResponse


def travel(request):
    return HttpResponse("""
    <!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Travel Agency — Best Tours</title>
  <style>
    :root{
      --bg:#f7fbff; --card:#ffffff; --muted:#64748b; --accent1:#0ea5e9; --accent2:#6366f1;
      --radius:14px; --shadow:0 10px 30px rgba(2,6,23,0.08);
      --maxw:1200px;
    }
    *{box-sizing:border-box;margin:0;padding:0}
    body{font-family:Inter, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial; background:var(--bg); color:#0f1724; line-height:1.4}
    header{background:linear-gradient(90deg,var(--accent2),var(--accent1)); color:#fff; padding:22px 18px; display:flex;align-items:center;justify-content:space-between;gap:12px}
    .brand{display:flex;align-items:center;gap:12px}
    .logo{width:52px;height:52px;border-radius:12px;background:linear-gradient(135deg,#06b6d4,#6366f1);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:18px}
    h1{font-size:20px}
    header .controls{display:flex;gap:10px;align-items:center}
    header input[type="search"]{padding:10px 14px;border-radius:999px;border:none;min-width:220px;outline:none}
    header .btn{background:rgba(255,255,255,0.12);color:#fff;border:0;padding:10px 14px;border-radius:10px;cursor:pointer;font-weight:600}
    main{max-width:var(--maxw);margin:26px auto;padding:0 18px}

    .filters{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px;align-items:center}
    .filters select, .filters input[type="number"]{padding:10px;border-radius:10px;border:1px solid #e6eef6;outline:none;background:#fff}
    .filters .chip{padding:8px 12px;border-radius:999px;border:1px solid #e6eef6;background:#fff;cursor:pointer}

    .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
    @media (max-width:1000px){.grid{grid-template-columns:repeat(2,1fr)}}
    @media (max-width:620px){.grid{grid-template-columns:1fr}}

    .card{background:var(--card);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);transition:transform .18s}
    .card:hover{transform:translateY(-8px)}
    .card .media{height:200px;overflow:hidden}
    .card .media img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .25s}
    .card:hover .media img{transform:scale(1.04)}
    .card-body{padding:14px;display:flex;flex-direction:column;gap:8px}
    .meta{display:flex;gap:10px;align-items:center;font-size:13px;color:var(--muted)}
    .title{font-weight:800;color:#041024;font-size:16px}
    .desc{font-size:13px;color:#475569;min-height:36px}
    .row{display:flex;justify-content:space-between;align-items:center;gap:12px}
    .price{font-weight:900;color:var(--accent1);font-size:15px}
    .actions{display:flex;gap:8px}
    .btn-ghost{padding:8px 10px;border-radius:10px;border:1px solid #e6eef6;background:transparent;cursor:pointer}
    .btn-primary{padding:8px 12px;border-radius:10px;border:0;background:linear-gradient(90deg,var(--accent2),var(--accent1));color:#fff;cursor:pointer;font-weight:700}

    /* modal */
    .backdrop{position:fixed;inset:0;background:rgba(2,6,23,0.5);display:none;align-items:center;justify-content:center;padding:16px;z-index:60}
    .modal{width:100%;max-width:900px;background:#fff;border-radius:12px;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;gap:0}
    .modal .left{height:420px;background:#f3f4f6}
    .modal .left img{width:100%;height:100%;object-fit:cover;display:block}
    .modal .right{padding:18px;display:flex;flex-direction:column;gap:10px}
    .close{position:absolute;right:18px;top:18px;background:#fff;border-radius:999px;border:0;padding:8px;cursor:pointer}

    .empty{padding:40px;text-align:center;color:var(--muted)}

    footer{max-width:var(--maxw);margin:18px auto 40px;padding:0 18px;color:var(--muted);font-size:13px;text-align:center}
  </style>
</head>
<body>
  <header>
    <div class="brand">
      <div class="logo">TRV</div>
      <div>
        <h1>Travel Agency</h1>
        <div style="font-size:12px;color:rgba(255,255,255,0.9)">Eng yaxshi paketlar — xavfsiz bron</div>
      </div>
    </div>

    <div class="controls">
      <input type="search" id="q" placeholder="Qidiruv: manzil yoki paket..." oninput="applyFilters()" />
      <button class="btn" onclick="clearFilters()">Tozalash</button>
    </div>
  </header>

  <main>
    <div class="filters" aria-hidden="false">
      <select id="region" onchange="applyFilters()">
        <option value="">Barchasi</option>
        <option value="beach">Qirgʻoq</option>
        <option value="mountain">Togʻ</option>
        <option value="city">Shahar</option>
        <option value="safari">Safari</option>
      </select>

      <input type="number" id="minPrice" placeholder="Min narx (so'm)" oninput="applyFilters()" />
      <input type="number" id="maxPrice" placeholder="Max narx (so'm)" oninput="applyFilters()" />

      <div class="chip" onclick="sortToggle()">Sort: <span id="sortLabel">Yangi</span></div>
    </div>

    <section id="grid" class="grid" aria-live="polite"></section>
    <div id="empty" class="empty" style="display:none">Hech qanday paket topilmadi — boshqa talablarga urinib koʻring.</div>
  </main>

  <div class="backdrop" id="backdrop" onclick="closeModal(event)">
    <div class="modal" role="dialog" aria-modal="true" onclick="event.stopPropagation()">
      <button class="close" onclick="closeModal()">✕</button>
      <div class="left">
        <img id="modalImg" src="" alt="">
      </div>
      <div class="right">
        <h2 id="modalTitle"></h2>
        <div id="modalMeta" class="meta"></div>
        <p id="modalDesc" style="color:#475569"></p>
        <div style="margin-top:auto;display:flex;gap:10px;align-items:center">
          <div style="font-weight:900;font-size:18px;color:var(--accent1)" id="modalPrice"></div>
          <button class="btn-primary" id="bookBtn">Bron qilish</button>
          <button class="btn-ghost" onclick="closeModal()">Yopish</button>
        </div>
      </div>
    </div>
  </div>

  <footer>© <span id="year"></span> Travel Agency — Sayohatingiz xotiraga to‘lsin</footer>

  <script>
    document.getElementById('year').textContent = new Date().getFullYear();

    // sample tours (images from Unsplash)
    const tours = [
      { id:1, title:"Maldiv orollariga sayohat", region:"beach", duration:7, price:7800000, image:"https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1200&auto=format&fit=crop", desc:"Oq qum, kristal suv va dam olish. 5 yulduzli resort, barcha ovqatlar kiradi."},
      { id:2, title:"Nepal — Everest bazasi trek", region:"mountain", duration:12, price:6200000, image:"https://images.unsplash.com/photo-1501785888041-af3ef285b470?q=80&w=1200&auto=format&fit=crop", desc:"Togʻ trek, mahalliy qoʻllab-quvvatlash, kemping va gid bilan 12 kunlik sarguzasht."},
      { id:3, title:"Parij va Rim — madaniyat tur", region:"city", duration:8, price:9400000, image:"https://images.unsplash.com/photo-1505765050371-6a3d9b1fd5b2?q=80&w=1200&auto=format&fit=crop", desc:"Museylar, gastronomiya va shahar yoritilishi. Transport va arzon mehmonxonalar kiradi."},
      { id:4, title:"Tanzaniya — Serengeti safari", region:"safari", duration:6, price:8300000, image:"https://images.unsplash.com/photo-1519125323398-675f0ddb6308?q=80&w=1200&auto=format&fit=crop", desc:"Yovvoyi tabiatni yaqin kuzatish, malakali gid va kamping."},
      { id:5, title:"Turkiya — Bodrum qirgʻoqlari", region:"beach", duration:5, price:4900000, image:"https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1200&auto=format&fit=crop", desc:"Yaqin yoʻllar, plyaj va suv sporti imkoniyatlari."},
      { id:6, title:"Gruziya — Qishki togʻ dam", region:"mountain", duration:4, price:3200000, image:"https://images.unsplash.com/photo-1482192596544-9eb780fc7f66?q=80&w=1200&auto=format&fit=crop", desc:"Ski, issiq choy va mahalliy taomlar bilan dam olish kunlari."},
      { id:7, title:"Tokio — Zamonaviy va anʼanaviy", region:"city", duration:7, price:10100000, image:"https://images.unsplash.com/photo-1549692520-acc6669e2f0c?q=80&w=1200&auto=format&fit=crop", desc:"Texno-shahar, sushi, madaniyat va kechki hayot."},
      { id:8, title:"Islandiya — tabiiy tabiat", region:"mountain", duration:9, price:13800000, image:"https://images.unsplash.com/photo-1501785888041-af3ef285b470?q=80&w=1200&auto=format&fit=crop", desc:"Geyzerlar, sharsharalar va shimoliy chiroqlar."}
    ];

    let sortMode = 'newest';

    function currency(n){
      return n.toLocaleString('ru-RU') + " so'm";
    }

    function render(list){
      const grid = document.getElementById('grid');
      grid.innerHTML = '';
      if(list.length === 0){
        document.getElementById('empty').style.display = 'block';
        return;
      } else document.getElementById('empty').style.display = 'none';

      list.forEach(t=>{
        const el = document.createElement('article');
        el.className = 'card';
        el.innerHTML = `
          <div class="media"><img src="${t.image}" alt="${t.title}" loading="lazy"></div>
          <div class="card-body">
            <div class="meta">${t.region.toUpperCase()} · ${t.duration} kun</div>
            <div class="title">${t.title}</div>
            <div class="desc">${t.desc}</div>
            <div class="row">
              <div class="price">${currency(t.price)}</div>
              <div class="actions">
                <button class="btn-ghost" onclick="openModal(${t.id})">Batafsil</button>
                <button class="btn-primary" onclick="bookTour(${t.id})">Bron qilish</button>
              </div>
            </div>
          </div>
        `;
        grid.appendChild(el);
      });
    }

    function applyFilters(){
      const q = (document.getElementById('q').value || '').toLowerCase();
      const region = document.getElementById('region').value;
      const min = Number(document.getElementById('minPrice').value || 0);
      const max = Number(document.getElementById('maxPrice').value || 1e15);

      let list = tours.filter(t=>{
        const matchQ = q === '' || t.title.toLowerCase().includes(q) || t.desc.toLowerCase().includes(q);
        const matchRegion = !region || t.region === region;
        const matchPrice = t.price >= min && t.price <= max;
        return matchQ && matchRegion && matchPrice;
      });

      if(sortMode === 'price-asc') list.sort((a,b)=>a.price-b.price);
      else if(sortMode === 'price-desc') list.sort((a,b)=>b.price-a.price);
      // newest: original order

      render(list);
    }

    function clearFilters(){
      document.getElementById('q').value = '';
      document.getElementById('region').value = '';
      document.getElementById('minPrice').value = '';
      document.getElementById('maxPrice').value = '';
      sortMode = 'newest'; document.getElementById('sortLabel').textContent = 'Yangi';
      applyFilters();
    }

    function sortToggle(){
      if(sortMode === 'newest'){ sortMode = 'price-asc'; document.getElementById('sortLabel').textContent='Narx ↑'; }
      else if(sortMode === 'price-asc'){ sortMode = 'price-desc'; document.getElementById('sortLabel').textContent='Narx ↓'; }
      else { sortMode = 'newest'; document.getElementById('sortLabel').textContent='Yangi'; }
      applyFilters();
    }

    function openModal(id){
      const t = tours.find(x=>x.id===id);
      if(!t) return;
      document.getElementById('modalImg').src = t.image;
      document.getElementById('modalTitle').textContent = t.title;
      document.getElementById('modalMeta').textContent = `${t.region.toUpperCase()} · ${t.duration} kun`;
      document.getElementById('modalDesc').textContent = t.desc;
      document.getElementById('modalPrice').textContent = currency(t.price);
      document.getElementById('backdrop').style.display = 'flex';
      document.getElementById('bookBtn').onclick = ()=>bookTour(id);
    }

    function closeModal(e){
      if(e && e.target !== document.getElementById('backdrop')) return;
      document.getElementById('backdrop').style.display = 'none';
    }

    function bookTour(id){
      const t = tours.find(x=>x.id===id);
      if(!t) return;
      alert(`${t.title} uchun bron qabul qilindi.\nBiz siz bilan tez orada bog'lanamiz!`);
      closeModal();
    }

    // init
    applyFilters();
  </script>
</body>
</html>
                        
""")