import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [activePage, setActivePage] = useState('Главная')

  const [assignments, setAssignments] = useState([])
  const [loadingAssignments, setLoadingAssignments] = useState(false)
  const [assignmentsError, setAssignmentsError] = useState('')

  const [schedules, setSchedules] = useState([])
  const [loadingSchedule, setLoadingSchedule] = useState(false)

  const [materials, setMaterials] = useState([])
  const [loadingMaterials, setLoadingMaterials] = useState(false)
  const [materialsError, setMaterialsError] = useState('')

  const menuItems = [
    'Главная',
    'Расписание',
    'Задания',
    'Материалы',
    'Оценки',
    'Уведомления',
    'Настройки',
  ]

  // Загрузка заданий
  useEffect(() => {
    if (activePage !== 'Задания') return

    const loadAssignments = async () => {
      setLoadingAssignments(true)
      setAssignmentsError('')

      try {
        const response = await fetch('/api/assignments/')

        if (!response.ok) {
          throw new Error('Ошибка загрузки заданий')
        }

        const data = await response.json()
        setAssignments(data.assignments || [])
      } catch (error) {
        setAssignmentsError(error.message)
      } finally {
        setLoadingAssignments(false)
      }
    }

    loadAssignments()
  }, [activePage])

  // Загрузка расписания
  useEffect(() => {
    if (activePage !== 'Расписание') return

    const loadSchedule = async () => {
      setLoadingSchedule(true)

      try {
        const response = await fetch('/api/schedule/')

        if (!response.ok) {
          throw new Error('Ошибка загрузки расписания')
        }

        const data = await response.json()
        setSchedules(data.schedules || [])
      } catch (error) {
        console.error(error)
      } finally {
        setLoadingSchedule(false)
      }
    }

    loadSchedule()
  }, [activePage])

  // Загрузка учебных материалов
  useEffect(() => {
    if (activePage !== 'Материалы') return

    const loadMaterials = async () => {
      setLoadingMaterials(true)
      setMaterialsError('')

      try {
        const response = await fetch('/api/materials/')

        if (!response.ok) {
          throw new Error('Не удалось загрузить материалы')
        }

        const data = await response.json()
        setMaterials(data.materials || [])
      } catch (error) {
        setMaterialsError(error.message)
      } finally {
        setLoadingMaterials(false)
      }
    }

    loadMaterials()
  }, [activePage])

  const renderHome = () => (
    <>
      <section className="welcome-card">
        <div>
          <span>YOUR STUDY SPACE</span>
          <h1>Привет, студент! 👋</h1>
          <p>Хорошего дня и продуктивной учёбы!</p>
        </div>
        <div className="welcome-icons">💻 📚</div>
      </section>

      <section className="stats-grid">
        <div className="panel">
          <h3>📚 Предметы</h3>
          <h2>6</h2>
          <p>В этом семестре</p>
        </div>

        <div className="panel">
          <h3>📝 Задания</h3>
          <h2>{assignments.length}</h2>
          <p>Загружено из системы</p>
        </div>

        <div className="panel">
          <h3>⭐ Средний балл</h3>
          <h2>—</h2>
          <p>Ожидает оценок</p>
        </div>
      </section>

      <section className="dashboard-grid">
        <div className="panel">
          <h3>📅 Расписание на сегодня</h3>
          <p>09:00 – 10:20 | Web Development</p>
          <p>10:40 – 12:00 | Database Systems</p>
          <p>13:00 – 14:20 | English B1</p>
        </div>

        <div className="panel">
          <h3>📝 Ближайшие задания</h3>
          {assignments.length > 0 ? (
            assignments.slice(0, 3).map((item) => (
              <p key={item.id}>{item.title}</p>
            ))
          ) : (
            <p>Пока нет загруженных заданий</p>
          )}
          <button onClick={() => setActivePage('Задания')}>
            Все задания →
          </button>
        </div>

        <div className="panel">
          <h3>🔔 Уведомления</h3>
          <p>Добро пожаловать в StudentHub!</p>
          <p>Следи за новыми заданиями.</p>
        </div>

        <div className="panel">
          <h3>⭐ Ваши оценки</h3>
          <p>Оценки появятся после проверки работ.</p>
        </div>
      </section>
    </>
  )

  const renderAssignments = () => (
    <section className="assignments-section">
      <h2>📚 Мои задания</h2>
      <p>Задания от преподавателей</p>

      {loadingAssignments && <p>Загрузка заданий...</p>}

      {assignmentsError && (
        <p style={{ color: 'red' }}>{assignmentsError}</p>
      )}

      {!loadingAssignments &&
        !assignmentsError &&
        assignments.length === 0 && (
          <div className="panel">
            <p>Пока заданий нет.</p>
          </div>
        )}

      <div className="assignments-list">
        {assignments.map((item) => (
          <div className="panel" key={item.id}>
            <h3>{item.title}</h3>
            <p>{item.description}</p>
            <p><strong>Предмет:</strong> {item.subject}</p>
            <p><strong>Группа:</strong> {item.group}</p>
            <p><strong>Преподаватель:</strong> {item.teacher}</p>
            <p>
              <strong>Срок сдачи:</strong>{' '}
              {item.deadline
                ? new Date(item.deadline).toLocaleString('ru-RU')
                : 'Не указан'}
            </p>
          </div>
        ))}
      </div>
    </section>
  )

  const renderSchedule = () => (
    <section>
      <h2>📅 Моё расписание</h2>

      {loadingSchedule && <p>Загрузка расписания...</p>}

      {!loadingSchedule && schedules.length === 0 && (
        <div className="panel">
          <p>Пока расписание не добавлено.</p>
        </div>
      )}

      {schedules.map((item) => (
        <div className="panel" key={item.id}>
          <h3>{item.subject}</h3>
          <p>День: {item.day_display}</p>
          <p>Время: {item.start_time} – {item.end_time}</p>
          <p>Преподаватель: {item.teacher || 'Не указан'}</p>
          <p>Аудитория: {item.classroom}</p>
          <p>Группа: {item.group}</p>
        </div>
      ))}
    </section>
  )

  // Страница учебных материалов
  const renderMaterials = () => (
    <section className="materials-section">
      <h2>📚 Учебные материалы</h2>
      <p>Лекции, учебники и дополнительные материалы от преподавателей.</p>

      {loadingMaterials && (
        <div className="panel">
          <p>Загрузка учебных материалов...</p>
        </div>
      )}

      {materialsError && (
        <div className="panel">
          <p style={{ color: 'red' }}>{materialsError}</p>
        </div>
      )}

      {!loadingMaterials &&
        !materialsError &&
        materials.length === 0 && (
          <div className="panel">
            <h3>📂 Материалов пока нет</h3>
            <p>Когда преподаватели добавят материалы, они появятся здесь.</p>
          </div>
        )}

      <div className="materials-list">
        {materials.map((item) => (
          <div className="panel" key={item.id}>
            <h3>📄 {item.title}</h3>

            <p>{item.description || 'Описание отсутствует.'}</p>

            <p>
              <strong>Предмет:</strong> {item.subject}
            </p>

            <p>
              <strong>Группа:</strong> {item.group}
            </p>

            <p>
              <strong>Преподаватель:</strong> {item.teacher}
            </p>

            <p>
              <strong>Дата загрузки:</strong> {item.uploaded_at}
            </p>

            {item.file && (
              <a
                href={item.file.startsWith('http')
                  ? item.file
                  : `http://127.0.0.1:8000${item.file}`}
                target="_blank"
                rel="noreferrer"
                className="material-link"
              >
                📥 Открыть / скачать материал
              </a>
            )}
          </div>
        ))}
      </div>
    </section>
  )

  const renderOtherPage = () => (
    <section className="panel page-placeholder">
      <h1>{activePage}</h1>
      <p>Добро пожаловать в раздел StudentHub!</p>
      <p>Этот раздел будет подключён на следующем этапе разработки.</p>
    </section>
  )

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">🎓</div>
          <h2>StudentHub</h2>
          <p>Учись. Планируй. Развивайся ♡</p>
        </div>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              className={
                activePage === item ? 'nav-item active' : 'nav-item'
              }
              onClick={() => setActivePage(item)}
            >
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <p>😺</p>
          <p>Ты справишься!</p>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <input placeholder="🔍 Поиск по сайту..." />
          <div className="avatar">S</div>
        </header>

        {activePage === 'Главная'
          ? renderHome()
          : activePage === 'Задания'
            ? renderAssignments()
            : activePage === 'Расписание'
              ? renderSchedule()
              : activePage === 'Материалы'
                ? renderMaterials()
                : renderOtherPage()}
      </main>
    </div>
  )
}

export default App
