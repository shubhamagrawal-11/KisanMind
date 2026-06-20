import { Link, useLocation } from 'react-router-dom'
import { Sprout, LayoutDashboard, Camera, Home } from 'lucide-react'
import { useLanguage } from './LanguageContext'

const navLinks = [
  { to: '/',          key: 'home',      icon: Home },
  { to: '/analyze',   key: 'analyze',   icon: Camera },
  { to: '/dashboard', key: 'dashboard', icon: LayoutDashboard },
]

export default function Navbar() {
  const { pathname } = useLocation()
  const { language, setLanguage, t } = useLanguage()

  return (
    <nav className="bg-primary-700 text-white shadow-lg sticky top-0 z-50">
      <div className="container mx-auto px-4 max-w-5xl">
        <div className="flex items-center justify-between h-16">
          
          <Link to="/" className="flex items-center gap-2 font-bold text-xl">
            <Sprout className="w-7 h-7 text-primary-200" />
            <span>KisanMind</span>
            <span className="text-primary-300 text-sm font-normal hidden sm:block">– {t('advisor')}</span>
          </Link>

          
          <div className="flex items-center gap-2 sm:gap-4">
            <div className="flex items-center gap-1">
              {navLinks.map(({ to, key, icon: Icon }) => (
                <Link
                  key={to}
                  to={to}
                  className={`flex items-center gap-1.5 px-3 py-2 rounded-lg text-sm font-medium transition-all
                    ${pathname === to
                      ? 'bg-primary-600 text-white'
                      : 'text-primary-100 hover:bg-primary-600 hover:text-white'
                    }`}
                >
                  <Icon className="w-4 h-4" />
                  <span className="hidden sm:block">{t(key)}</span>
                </Link>
              ))}
            </div>

            
            <div className="flex items-center bg-primary-800 rounded-lg p-0.5 border border-primary-600">
              <button
                onClick={() => setLanguage('en')}
                className={`px-2.5 py-1 rounded-md text-xs font-bold transition-all ${
                  language === 'en'
                    ? 'bg-primary-600 text-white shadow-sm'
                    : 'text-primary-200 hover:text-white'
                }`}
              >
                EN
              </button>
              <button
                onClick={() => setLanguage('hi')}
                className={`px-2.5 py-1 rounded-md text-xs font-bold transition-all ${
                  language === 'hi'
                    ? 'bg-primary-600 text-white shadow-sm'
                    : 'text-primary-200 hover:text-white'
                }`}
              >
                हिं
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>
  )
}
