(function () {
  const BATAS_RENDAH = 15 * 60;
  const dua = n => String(n).padStart(2, "0");
  const format = d => {
    const j = Math.floor(d / 3600), m = Math.floor((d % 3600) / 60), s = d % 60;
    return j ? j + ":" + dua(m) + ":" + dua(s) : dua(m) + ":" + dua(s);
  };

  const kartu = [...document.querySelectorAll(".mading-kartu")].map(el => ({
    el,
    teks: el.querySelector(".mading-timer-teks"),
    bar: el.querySelector(".mading-bar i"),
    total: Number(el.dataset.total),
    akhir: Date.now() + Number(el.dataset.sisa) * 1000,
    selesai: false,
  }));

  function tick() {
    const sekarang = Date.now();
    kartu.forEach(k => {
      if (k.selesai) return;
      const sisa = Math.max(0, Math.round((k.akhir - sekarang) / 1000));
      if (sisa === 0) {                       // waktu habis
        k.selesai = true;
        if (k.el.hasAttribute("data-tetap")) {
          k.teks.textContent = "Habis";
          k.bar.style.width = "0%";
          return;
        }
        k.el.remove();
        return;
      }
      k.teks.textContent = format(sisa);
      k.bar.style.width = Math.min(100, (sisa / k.total) * 100) + "%";
      k.el.classList.toggle("rendah", sisa < BATAS_RENDAH);
    });
    if (kartu.length && kartu.every(k => k.selesai)) {
      const kosong = document.querySelector(".mading-kosong");
      if (kosong) kosong.hidden = false;
    }
  }

  tick();
  setInterval(tick, 1000);
  
})();