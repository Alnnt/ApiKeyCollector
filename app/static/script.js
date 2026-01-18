// Copy API key buttons and simple client-side search
document.addEventListener('DOMContentLoaded', function(){
  // Copy buttons
  document.querySelectorAll('.btn.tiny[data-apikey]').forEach(function(btn){
    btn.addEventListener('click', function(){
      const key = btn.getAttribute('data-apikey');
      if(!key) return;
      navigator.clipboard && navigator.clipboard.writeText(key).then(function(){
        btn.textContent = '已复制';
        setTimeout(()=>btn.textContent = '复制', 2000);
      }, function(){
        // fallback
        const ta = document.createElement('textarea');
        ta.value = key; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); document.body.removeChild(ta);
        btn.textContent = '已复制'; setTimeout(()=>btn.textContent = '复制',2000);
      });
    });
  });

  // Search filter
  const search = document.getElementById('search');
  if(search){
    search.addEventListener('input', function(){
      const q = this.value.trim().toLowerCase();
      const rows = document.querySelectorAll('#rows tr');
      rows.forEach(r=>{
        const text = r.innerText.toLowerCase();
        r.style.display = q && !text.includes(q) ? 'none' : '';
      });
    });
  }
});

