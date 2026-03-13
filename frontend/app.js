document.addEventListener('DOMContentLoaded', () => {
    // 1. Setup Tabs Logic
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            // Remove active from all
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));

            // Add active to clicked
            btn.classList.add('active');
            const targetId = `${btn.dataset.tab}-tab`;
            document.getElementById(targetId).classList.add('active');
        });
    });

    // 2. Render Data
    if (typeof REDDIT_DATA !== 'undefined') {
        renderPosts('n8n', REDDIT_DATA['n8n']);
        // Handle utf-8 string from python dictionary key if it failed
        const automacaoKey = REDDIT_DATA['automação'] ? 'automação' : 'automa\u00e7\u00e3o'; // fallback
        renderPosts('automação', REDDIT_DATA[automacaoKey] || REDDIT_DATA['automação']);
    } else {
        console.error("REDDIT_DATA is not defined. Ensure data.js is loaded properly.");
        document.getElementById('n8n-posts').innerHTML = `<p style="text-align:center; color:#ff4500; width:100%;">Erro: Dados não encontrados.</p>`;
    }
});

function formatTime(timestamp) {
    const date = new Date(timestamp * 1000);
    return date.toLocaleDateString('pt-BR', { day: '2-digit', month: 'short', year: 'numeric' });
}

function renderPosts(tabId, posts) {
    const container = document.getElementById(`${tabId}-posts`);
    
    if (!posts || posts.length === 0) {
        container.innerHTML = `<div style="text-align:center; width:100%; grid-column: 1/-1; padding: 2rem; color: #94a3b8;">Nenhum post encontrado para este tópico.</div>`;
        return;
    }

    container.innerHTML = '';
    
    posts.forEach((post, index) => {
        const dateStr = post.created_utc ? formatTime(post.created_utc) : 'Recente';
        
        const card = document.createElement('a');
        card.href = post.url;
        card.target = "_blank";
        card.className = "post-card";
        
        // Staggered animation delay based on index
        card.style.animationDelay = `${index * 0.1}s`;
        card.style.animationFillMode = 'both';
        card.style.animationName = 'slideUp';
        card.style.animationDuration = '0.5s';

        card.innerHTML = `
            <div class="post-rank">#${index + 1}</div>
            
            <div class="post-meta-top">
                <span class="subreddit-badge">r/${post.subreddit}</span>
                <span class="date"><i class="fa-regular fa-clock"></i> ${dateStr}</span>
            </div>
            
            <h3 class="post-title">${post.title}</h3>
            
            <div class="post-stats">
                <div style="display: flex; gap: 1rem;">
                    <div class="stat-item" title="Upvotes">
                        <i class="fa-solid fa-arrow-up"></i> ${post.score}
                    </div>
                    <div class="stat-item comments" title="Comentários">
                        <i class="fa-solid fa-comment"></i> ${post.num_comments}
                    </div>
                </div>
                
                <div class="stat-item total-engagement" title="Engajamento Total">
                    <i class="fa-solid fa-fire"></i> ${post.engagement}
                </div>
            </div>
        `;
        
        container.appendChild(card);
    });
}
