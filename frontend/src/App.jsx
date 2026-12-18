
import React, { useState } from 'react'
import './App.css'

function App() {
  const [activePage, setActivePage] = useState('Главная')

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">🎓</div>
          <h2>StudentHub</h2>
          <p>Учись. Планируй. Развивайся ♡</p>
        </div>

        <nav>
          {['Главная', 'Расписание', 'Задания', 'Материалы', 'Оценки', 'Уведомления', 'Настройки'].map(item => (
            <button
              key={item}
              className={activePage === item ? 'nav-item active' : 'nav-item'}
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          🐱
          <p>Ты справишься! ♡</p>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <input placeholder="⌕  Поиск по сайту..." />
          <div className="avatar">S</div>
        </header>

        {activePage === 'Главная' ? (
          <>
            <section className="welcome-card">
              <div>
                <span>YOUR STUDY SPACE</span>
                <h1>Привет, студент! 👋</h1>
                <p>Хорошего дня и продуктивной учёбы! ♡</p>
              </div>
              <div className="welcome-icons">💻 ☕ 📚</div>
            </section>

            <section className="stats-grid">
              {[
                ['📖', '5', 'Предметов'],
                ['☑', '2', 'Активных задания'],
                ['📅', '3', 'Ближайших событий'],
                ['⭐', '4.8', 'Средний балл']
              ].map(item => (
                <div className="stat-card" key={item[2]}>
                  <span>{item[0]}</span>
                  <div>
                    <h2>{item[1]}</h2>
                    <p>{item[2]}</p>
                  </div>
                </div>
              ))}
            </section>

            <section className="content-grid">
              <div className="panel">
                <h3>📅 Расписание на сегодня</h3>
                <p>09:00 – 10:20　 Web Development</p>
                <p>10:40 – 12:00　 Database Systems</p>
                <p>13:00 – 14:20　 English B1</p>
              </div>

              <div className="panel">
                <h3>☑ Ближайшие задания</h3>
                <p>React Project — 4 дня</p>
                <p>Эссе по английскому — 6 дней</p>
              </div>

              <div className="panel">
                <h3>🔔 Уведомления</h3>
                <p>Новое задание: React Project</p>
                <p>Изменилось расписание</p>
                <p>Преподаватель оставил комментарий</p>
              </div>

              <div className="panel">
                <h3>⭐ Ваши оценки</h3>
                <p>Web Development — A</p>
                <p>Database Systems — A-</p>
                <p>English B1 — B+</p>
              </div>
            </section>
          </>
        ) : (
          <section className="panel page-placeholder">
            <h1>{activePage}</h1>
            <p>Добро пожаловать в раздел StudentHub!</p>
          </section>
        )}
      </main>
    </div>
  )
}

export default App
