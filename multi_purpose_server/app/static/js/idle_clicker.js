document.addEventListener('DOMContentLoaded', () => {
    const startBtn = document.getElementById('start-btn');
    const returnHomeBtn = document.getElementById('return-home-btn');
    const clickBtn = document.getElementById('click-button');
    const scoreDisplay = document.getElementById('score-display');
    const upgradesDiv = document.getElementById('upgrades');

    let points = 0;
    let pointsPerClick = 1;
    let autoClickers = 0;

    // Define upgrades
    const upgrades = [
        { name: 'Double Click', cost: 50, type: 'multiplier', bought: false },
        { name: 'Auto Clicker', cost: 100, type: 'auto', bought: false }
    ];

    // Start button
    startBtn.addEventListener('click', () => {
        startBtn.style.display = 'none';
    });

    // Return Home button
    returnHomeBtn.addEventListener('click', () => {
        window.location.href = '/';
    });

    // Click button
    clickBtn.addEventListener('click', () => {
        points += pointsPerClick;
        updateScore();
    });

    // Auto-clicker function
    setInterval(() => {
        if (autoClickers > 0) {
            points += autoClickers;
            updateScore();
        }
    }, 1000);

    // Update score display
    function updateScore() {
        scoreDisplay.textContent = `Points: ${points}`;
        renderUpgrades();
    }

    // Render upgrade buttons
    function renderUpgrades() {
        upgradesDiv.innerHTML = '';
        upgrades.forEach((u, index) => {
            if (!u.bought && points >= u.cost) {
                const btn = document.createElement('button');
                const nameSpan = document.createElement('span');
                nameSpan.className = 'upgrade-name';
                nameSpan.textContent = u.name;

                const costSpan = document.createElement('span');
                costSpan.className = 'upgrade-cost';
                costSpan.textContent = ` (${u.cost} pts)`;

                btn.appendChild(nameSpan);
                btn.appendChild(costSpan);

                btn.addEventListener('click', () => buyUpgrade(index));
                upgradesDiv.appendChild(btn);
            }
        });
    }

    // Buy upgrade
    function buyUpgrade(index) {
        const upgrade = upgrades[index];
        if (points >= upgrade.cost) {
            points -= upgrade.cost;
            upgrade.bought = true;
            if (upgrade.type === 'multiplier') pointsPerClick *= 2;
            if (upgrade.type === 'auto') autoClickers += 1;
            updateScore();
        }
    }

    // Initial render
    updateScore();
});