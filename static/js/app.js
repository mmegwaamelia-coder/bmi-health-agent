document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('healthForm');
    const reportSection = document.getElementById('report');
    const formSection = document.getElementById('formSection');
    const recordsSection = document.getElementById('recordsSection');

    // Tab navigation
    document.querySelectorAll('.nav-tabs button').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.nav-tabs button').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
            btn.classList.add('active');
            document.getElementById(btn.dataset.tab).classList.add('active');
            if (btn.dataset.tab === 'recordsSection') loadRecords();
        });
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const submitBtn = form.querySelector('button[type="submit"]');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Analyzing...';

        const data = {
            name: form.name.value,
            age: parseInt(form.age.value),
            gender: form.gender.value,
            weight_kg: parseFloat(form.weight_kg.value),
            height_cm: parseFloat(form.height_cm.value),
            activity_level: form.activity_level.value,
            blood_sugar: form.blood_sugar.value ? parseFloat(form.blood_sugar.value) : null,
            blood_group: form.blood_group.value || null,
            blood_pressure_systolic: form.bp_systolic.value ? parseInt(form.bp_systolic.value) : null,
            blood_pressure_diastolic: form.bp_diastolic.value ? parseInt(form.bp_diastolic.value) : null,
            genotype: form.genotype.value || null,
            current_medications: form.medications.value || null,
            medical_conditions: form.conditions.value || null,
        };

        try {
            const createRes = await fetch('/api/records', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data),
            });
            const createData = await createRes.json();

            const reportRes = await fetch(`/api/report/${createData.id}`);
            const report = await reportRes.json();

            renderReport(report);
        } catch (err) {
            alert('An error occurred. Please try again.');
            console.error(err);
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = 'Get My Health Report';
        }
    });

    function renderReport(report) {
        formSection.style.display = 'none';
        reportSection.style.display = 'block';

        document.getElementById('reportName').textContent = report.name;
        document.getElementById('bmiValue').textContent = report.bmi.bmi;
        document.getElementById('bmiCategory').textContent = report.bmi.category;

        // Health risks
        const risksContainer = document.getElementById('healthRisks');
        risksContainer.innerHTML = report.health_risks.map(risk => `
            <div class="risk-item ${risk.severity}">
                <h4>${risk.risk}</h4>
                <p>${risk.detail}</p>
            </div>
        `).join('');

        // Meal plan
        const mealsContainer = document.getElementById('mealPlan');
        const meals = report.meal_plan.meals;
        document.getElementById('calorieTarget').textContent = report.meal_plan.daily_calorie_target;

        const dietaryNotes = report.meal_plan.dietary_notes;
        document.getElementById('dietaryNotes').innerHTML = dietaryNotes.map(n => `<li>${n}</li>`).join('');

        let mealsHtml = '';
        for (const [time, meal] of Object.entries(meals)) {
            if (time === 'snack') {
                mealsHtml += `
                    <div class="meal-card">
                        <h4>Snack</h4>
                        <div class="meal-name">${meal.suggestion}</div>
                        <div class="meal-meta">${meal.notes}</div>
                    </div>`;
            } else {
                mealsHtml += `
                    <div class="meal-card">
                        <h4>${time} <span style="font-weight:400;font-size:0.8rem;color:#6b7280">(${meal.region})</span></h4>
                        <div class="meal-name">${meal.meal}</div>
                        <div class="meal-meta">${meal.calories} kcal • ${meal.notes}</div>
                    </div>`;
            }
        }
        mealsContainer.innerHTML = mealsHtml;

        // Health tips
        const tipsContainer = document.getElementById('healthTips');
        tipsContainer.innerHTML = report.health_tips.map(tip => `
            <div class="tip-item priority-${tip.priority}">
                <div class="tip-category">${tip.category}</div>
                <div class="tip-text">${tip.tip}</div>
            </div>
        `).join('');

        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    window.showForm = function () {
        formSection.style.display = 'block';
        reportSection.style.display = 'none';
    };

    async function loadRecords() {
        const list = document.getElementById('recordsList');
        list.innerHTML = '<li>Loading...</li>';

        try {
            const res = await fetch('/api/records');
            const records = await res.json();

            if (records.length === 0) {
                list.innerHTML = '<li>No records yet. Submit the form to create one.</li>';
                return;
            }

            list.innerHTML = records.map(r => `
                <li>
                    <span><strong>${r.name}</strong> — ${r.created_at.split('T')[0] || r.created_at.split(' ')[0]}</span>
                    <button onclick="viewReport(${r.id})">View Report</button>
                </li>
            `).join('');
        } catch (err) {
            list.innerHTML = '<li>Error loading records.</li>';
        }
    }

    window.viewReport = async function (id) {
        try {
            const res = await fetch(`/api/report/${id}`);
            const report = await res.json();
            document.querySelectorAll('.nav-tabs button').forEach(b => b.classList.remove('active'));
            document.querySelector('[data-tab="formSection"]').classList.add('active');
            document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
            document.getElementById('formSection').classList.add('active');
            renderReport(report);
        } catch (err) {
            alert('Error loading report.');
        }
    };
});
