import type { SVGProps } from 'react'

type IconProps = SVGProps<SVGSVGElement>

const base: IconProps = {
  width: 17,
  height: 17,
  viewBox: '0 0 24 24',
  fill: 'none',
  stroke: 'currentColor',
  strokeWidth: 1.9,
  strokeLinecap: 'round',
  strokeLinejoin: 'round',
  'aria-hidden': true,
  focusable: 'false',
}

export function BrandLogoIcon(props: IconProps) {
  return (
    <svg width={28} height={28} viewBox="0 0 48 48" fill="none" aria-hidden="true" focusable="false" {...props}>
      {/* Notion Monochrome Ink Chibi Scholar Ears */}
      <circle cx="12.5" cy="13.5" r="5.6" fill="#262624" stroke="#191919" strokeWidth="2" />
      <circle cx="12.8" cy="13.8" r="2.6" fill="#E6E6E3" />
      <circle cx="35.5" cy="13.5" r="5.6" fill="#262624" stroke="#191919" strokeWidth="2" />
      <circle cx="35.2" cy="13.8" r="2.6" fill="#E6E6E3" />
      {/* Top ink antenna sprout */}
      <path d="M24 7.8C24 5.2 26.2 3.8 28.2 4.2" stroke="#191919" strokeWidth="1.9" strokeLinecap="round" />
      <circle cx="28.8" cy="4.3" r="2.1" fill="#FFFFFF" stroke="#191919" strokeWidth="1.7" />
      {/* Matte Ink Hood */}
      <path
        d="M7.2 27.5C7.2 15.2 14.2 9 24 9C33.8 9 40.8 15.2 40.8 27.5C40.8 36.2 35.2 41.2 24 41.2C12.8 41.2 7.2 36.2 7.2 27.5Z"
        fill="#262624"
        stroke="#191919"
        strokeWidth="2.1"
      />
      {/* Pure White Chibi Face */}
      <path
        d="M11 28.5C11 19.8 16.2 15.8 24 15.8C31.8 15.8 37 19.8 37 28.5C37 35.4 31.8 39 24 39C16.2 39 11 35.4 11 28.5Z"
        fill="#FFFFFF"
        stroke="#191919"
        strokeWidth="1.95"
      />
      {/* Ink Bangs */}
      <path
        d="M13.2 19.5Q18.2 22.6 21.6 18.2Q24 21.8 26.4 18.2Q29.8 22.6 34.8 19.5C32.5 16.4 28.5 15 24 15C19.5 15 15.5 16.4 13.2 19.5Z"
        fill="#191919"
        stroke="#191919"
        strokeWidth="1.6"
        strokeLinejoin="round"
      />
      {/* Monochrome Stipple Blush */}
      <ellipse cx="15" cy="31.6" rx="2.7" ry="1.5" fill="#D8D8D4" />
      <ellipse cx="33" cy="31.6" rx="2.7" ry="1.5" fill="#D8D8D4" />
      {/* Ink Eyes with White Catchlights */}
      <ellipse cx="18.2" cy="27.6" rx="2.4" ry="2.9" fill="#191919" />
      <circle cx="17.3" cy="26.4" r="1.05" fill="#FFFFFF" />
      <circle cx="19" cy="28.8" r="0.5" fill="#FFFFFF" />
      <ellipse cx="29.8" cy="27.6" rx="2.4" ry="2.9" fill="#191919" />
      <circle cx="28.9" cy="26.4" r="1.05" fill="#FFFFFF" />
      <circle cx="30.6" cy="28.8" r="0.5" fill="#FFFFFF" />
      {/* Minimalist Wireframe Glasses */}
      <circle cx="18.2" cy="27.6" r="4.8" stroke="#191919" strokeWidth="1.5" />
      <circle cx="29.8" cy="27.6" r="4.8" stroke="#191919" strokeWidth="1.5" />
      <path d="M23 27.4Q24 26.2 25 27.4" stroke="#191919" strokeWidth="1.5" strokeLinecap="round" />
      {/* Gentle Ink Smile */}
      <path d="M22.1 32.3Q24 34.2 25.9 32.3" stroke="#191919" strokeWidth="1.75" strokeLinecap="round" />
    </svg>
  )
}

export function ChibiMascotIllustration(props: IconProps) {
  return (
    <svg width={84} height={84} viewBox="0 0 84 84" fill="none" aria-hidden="true" focusable="false" {...props}>
      {/* Flat Notion Neutral Stone Backdrop Circle */}
      <circle cx="42" cy="43" r="36" fill="#F7F7F5" stroke="#E0E0DC" strokeWidth="1.5" />
      {/* Minimalist Monochrome Ink Spark Marks */}
      <path d="M67 17.5Q67 21 70.5 21Q67 21 67 24.5Q67 21 63.5 21Q67 21 67 17.5Z" fill="#191919" />
      <path d="M16.5 21.5Q16.5 24 19 24Q16.5 24 16.5 26.5Q16.5 24 14 24Q16.5 24 16.5 21.5Z" fill="#787774" />
      {/* Top Antenna Sprout */}
      <path d="M42 13.5C42 9.8 45.2 7.6 48 8.2" stroke="#191919" strokeWidth="2.2" strokeLinecap="round" />
      <circle cx="48.8" cy="8.3" r="2.9" fill="#FFFFFF" stroke="#191919" strokeWidth="1.9" />
      {/* Monochrome Chibi Hood Ears */}
      <circle cx="24" cy="21.5" r="7.5" fill="#262624" stroke="#191919" strokeWidth="2.2" />
      <circle cx="24.5" cy="22" r="3.7" fill="#E6E6E3" />
      <circle cx="60" cy="21.5" r="7.5" fill="#262624" stroke="#191919" strokeWidth="2.2" />
      <circle cx="59.5" cy="22" r="3.7" fill="#E6E6E3" />
      {/* Matte Ink Chibi Hood */}
      <path
        d="M17.2 40C17.2 23 27 14.8 42 14.8C57 14.8 66.8 23 66.8 40C66.8 50.8 59.4 56.8 42 56.8C24.6 56.8 17.2 50.8 17.2 40Z"
        fill="#262624"
        stroke="#191919"
        strokeWidth="2.3"
      />
      <path d="M26 20.8C31 17.8 36.2 17 41.5 17" stroke="#5C5B57" strokeWidth="1.9" strokeLinecap="round" />
      {/* Pure White Chibi Face */}
      <path
        d="M22 40.6C22 29.2 29.5 24 42 24C54.5 24 62 29.2 62 40.6C62 49.6 54.5 54 42 54C29.5 54 22 49.6 22 40.6Z"
        fill="#FFFFFF"
        stroke="#191919"
        strokeWidth="2.1"
      />
      {/* Crisp Ink Scalloped Bangs */}
      <path
        d="M25.2 28.2Q32.5 32.5 38.2 27Q42 31.8 45.8 27Q51.5 32.5 58.8 28.2C55.6 24.3 49.4 22.6 42 22.6C34.6 22.6 28.4 24.3 25.2 28.2Z"
        fill="#191919"
        stroke="#191919"
        strokeWidth="1.9"
        strokeLinejoin="round"
      />
      {/* Subtle Grey Ink-Wash Cheek Blush */}
      <ellipse cx="28" cy="44.2" rx="3.8" ry="2.1" fill="#DEDEDA" />
      <ellipse cx="56" cy="44.2" rx="3.8" ry="2.1" fill="#DEDEDA" />
      {/* Expressive Monochrome Chibi Eyes */}
      <ellipse cx="32.6" cy="39.5" rx="3.4" ry="4.1" fill="#191919" />
      <circle cx="31.3" cy="37.8" r="1.45" fill="#FFFFFF" />
      <circle cx="33.8" cy="41.2" r="0.7" fill="#FFFFFF" />
      <ellipse cx="51.4" cy="39.5" rx="3.4" ry="4.1" fill="#191919" />
      <circle cx="50.1" cy="37.8" r="1.45" fill="#FFFFFF" />
      <circle cx="52.6" cy="41.2" r="0.7" fill="#FFFFFF" />
      {/* Minimalist Ink Glasses */}
      <circle cx="32.6" cy="39.5" r="6.8" stroke="#191919" strokeWidth="1.8" />
      <circle cx="51.4" cy="39.5" r="6.8" stroke="#191919" strokeWidth="1.8" />
      <path d="M39.4 39.2Q42 37.3 44.6 39.2" stroke="#191919" strokeWidth="1.8" strokeLinecap="round" />
      {/* Gentle Ink Smile */}
      <path d="M39.2 45Q42 47.6 44.8 45" stroke="#191919" strokeWidth="2" strokeLinecap="round" />
      {/* Monochrome Open Hardcover Book */}
      <path
        d="M23 59L42 62.2L61 59V69.2L42 72.4L23 69.2Z"
        fill="#191919"
        stroke="#191919"
        strokeWidth="2.1"
        strokeLinejoin="round"
      />
      <path
        d="M24.6 56.4C30.4 54.8 37.2 55.8 42 59.3V70C37.2 66.8 30.4 65.8 24.6 67.2Z"
        fill="#FFFFFF"
        stroke="#191919"
        strokeWidth="1.95"
        strokeLinejoin="round"
      />
      <path
        d="M59.4 56.4C53.6 54.8 46.8 55.8 42 59.3V70C46.8 66.8 53.6 65.8 59.4 67.2Z"
        fill="#FFFFFF"
        stroke="#191919"
        strokeWidth="1.95"
        strokeLinejoin="round"
      />
      {/* Monochrome Bookmark Ribbon */}
      <path d="M42 64.5V74.5" stroke="#787774" strokeWidth="2.4" strokeLinecap="round" />
      {/* Chibi Paws holding book */}
      <ellipse cx="23.8" cy="62.2" rx="3.7" ry="3.1" fill="#FFFFFF" stroke="#191919" strokeWidth="2" />
      <ellipse cx="60.2" cy="62.2" rx="3.7" ry="3.1" fill="#FFFFFF" stroke="#191919" strokeWidth="2" />
    </svg>
  )
}

export function SparklesIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M12 3L14.3 9.7L21 12L14.3 14.3L12 21L9.7 14.3L3 12L9.7 9.7L12 3Z" />
    </svg>
  )
}

export function ShieldCheckIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M12 2.5 4.5 5.8v5.4c0 5 3.2 8.9 7.5 10.3 4.3-1.4 7.5-5.3 7.5-10.3V5.8z" />
      <path d="m9 12.2 2.1 2.1 4.1-4.3" />
    </svg>
  )
}

export function MessageSquareIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
    </svg>
  )
}

export function FileTextIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5z" />
      <polyline points="14 2 14 8 20 8" />
      <line x1="8" y1="13" x2="16" y2="13" />
      <line x1="8" y1="17" x2="13" y2="17" />
    </svg>
  )
}

export function UsersIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" />
      <circle cx="9" cy="7" r="4" />
      <path d="M22 21v-2a4 4 0 0 0-3-3.87" />
      <path d="M16 3.13a4 4 0 0 1 0 7.75" />
    </svg>
  )
}

export function PlusIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <line x1="12" y1="5" x2="12" y2="19" />
      <line x1="5" y1="12" x2="19" y2="12" />
    </svg>
  )
}

export function UploadIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
      <polyline points="17 8 12 3 7 8" />
      <line x1="12" y1="3" x2="12" y2="15" />
    </svg>
  )
}

export function DownloadIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
      <polyline points="7 10 12 15 17 10" />
      <line x1="12" y1="15" x2="12" y2="3" />
    </svg>
  )
}

export function SearchIcon(props: IconProps) {
  return (
    <svg {...base} width={16} height={16} {...props}>
      <circle cx="11" cy="11" r="7.5" />
      <path d="m20 20-3.6-3.6" />
    </svg>
  )
}

export function MailIcon(props: IconProps) {
  return (
    <svg {...base} width={16} height={16} {...props}>
      <rect width="20" height="16" x="2" y="4" rx="2.5" />
      <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />
    </svg>
  )
}

export function LockIcon(props: IconProps) {
  return (
    <svg {...base} width={16} height={16} {...props}>
      <rect width="18" height="11" x="3" y="11" rx="2.5" />
      <path d="M7 11V7a5 5 0 0 1 10 0v4" />
    </svg>
  )
}

export function ArrowUpRightIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <path d="M7 17 17 7" />
      <path d="M8 7h9v9" />
    </svg>
  )
}

export function ActivityIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <polyline points="22 12 18 12 15 21 9 3 6 12 2 12" />
    </svg>
  )
}

export function BriefcaseIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <rect width="20" height="14" x="2" y="7" rx="2" />
      <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16" />
    </svg>
  )
}

export function LayersIcon(props: IconProps) {
  return (
    <svg {...base} width={16} height={16} {...props}>
      <path d="m12 2 9 4.9-9 4.9-9-4.9Z" />
      <path d="m3 12 9 4.9 9-4.9" />
      <path d="m3 17 9 4.9 9-4.9" />
    </svg>
  )
}

export function SendIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="m22 2-7 20-4-9-9-4Z" />
      <path d="M22 2 11 13" />
    </svg>
  )
}

export function BookOpenIcon(props: IconProps) {
  return (
    <svg {...base} {...props}>
      <path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z" />
      <path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z" />
    </svg>
  )
}

export function ThumbsUpIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <path d="M7 10v12" />
      <path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z" />
    </svg>
  )
}

export function ThumbsDownIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <path d="M17 14V2" />
      <path d="M9 18.12 10 14H4.17a2 2 0 0 1-1.92-2.56l2.33-8A2 2 0 0 1 6.5 2H20a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.76a2 2 0 0 0-1.79 1.11L12 22a3.13 3.13 0 0 1-3-3.88Z" />
    </svg>
  )
}

export function LogOutIcon(props: IconProps) {
  return (
    <svg {...base} width={15} height={15} {...props}>
      <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" />
      <polyline points="16 17 21 12 16 7" />
      <line x1="21" y1="12" x2="9" y2="12" />
    </svg>
  )
}

export function CopyIcon(props: IconProps) {
  return (
    <svg {...base} width={14} height={14} {...props}>
      <rect width="13" height="13" x="9" y="9" rx="2" />
      <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
    </svg>
  )
}

export function CheckIcon(props: IconProps) {
  return (
    <svg {...base} width={14} height={14} {...props}>
      <polyline points="20 6 9 17 4 12" />
    </svg>
  )
}
