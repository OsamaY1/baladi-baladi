import QRCode from 'qrcode'
import { jsPDF } from 'jspdf'
import { doc, getDoc } from 'firebase/firestore'
import { db, PUBLIC_SITE_URL } from './firebase'

export async function getMenuUrl() {
  const snap = await getDoc(doc(db, 'site_settings', 'main'))
  const data = snap.exists() ? snap.data() : {}
  const base = (data?.public_site_url || PUBLIC_SITE_URL || window.location.origin).replace(/\/$/, '')
  return {
    menuUrl: `${base}/menu`,
    brand: data || {},
  }
}

export async function generateQrPngBlob(url) {
  const dataUrl = await QRCode.toDataURL(url, {
    errorCorrectionLevel: 'H',
    margin: 2,
    width: 1024,
    color: { dark: '#2a241c', light: '#fffaf0' },
  })
  const res = await fetch(dataUrl)
  return res.blob()
}

function loadFontFace(family, url) {
  const font = new FontFace(family, `url(${url})`)
  return font.load().then((f) => {
    document.fonts.add(f)
    return family
  })
}

async function ensureArabicFonts() {
  try {
    await Promise.all([
      loadFontFace('NotoNaskh', '/fonts/NotoNaskhArabic-Regular.ttf'),
      loadFontFace('NotoNaskhBold', '/fonts/NotoNaskhArabic-Bold.ttf'),
    ])
  } catch {
    // fallback to CSS fonts already on page
  }
}

/** Elegant A6 @ ~300dpi table card — cream/gold/olive for restaurant tables */
export async function generateMenuCardPngBlob() {
  await ensureArabicFonts()
  const { menuUrl, brand } = await getMenuUrl()
  const qrDataUrl = await QRCode.toDataURL(menuUrl, {
    errorCorrectionLevel: 'H',
    margin: 1,
    width: 680,
    color: { dark: '#2a241c', light: '#fffaf0' },
  })

  const width = 1240
  const height = 1748
  const canvas = document.createElement('canvas')
  canvas.width = width
  canvas.height = height
  const ctx = canvas.getContext('2d')

  const CREAM = '#f7f0e4'
  const CREAM_DEEP = '#efe4d2'
  const GOLD = '#c9a24a'
  const GOLD_SOFT = '#e0c57a'
  const OLIVE = '#4f6f3a'
  const INK = '#2a241c'
  const SOFT = '#8a7d6f'

  // parchment background
  ctx.fillStyle = CREAM
  ctx.fillRect(0, 0, width, height)

  // subtle diamond pattern
  ctx.save()
  ctx.strokeStyle = 'rgba(201,162,74,0.12)'
  ctx.lineWidth = 1
  for (let y = 40; y < height; y += 56) {
    for (let x = 40; x < width; x += 56) {
      ctx.beginPath()
      ctx.moveTo(x, y - 8)
      ctx.lineTo(x + 8, y)
      ctx.lineTo(x, y + 8)
      ctx.lineTo(x - 8, y)
      ctx.closePath()
      ctx.stroke()
    }
  }
  ctx.restore()

  // soft top wash
  const wash = ctx.createLinearGradient(0, 0, 0, 420)
  wash.addColorStop(0, 'rgba(79,111,58,0.08)')
  wash.addColorStop(1, 'rgba(247,240,228,0)')
  ctx.fillStyle = wash
  ctx.fillRect(0, 0, width, 420)

  // double gold frame
  ctx.strokeStyle = GOLD
  ctx.lineWidth = 10
  roundStroke(ctx, 36, 36, width - 72, height - 72, 28)
  ctx.strokeStyle = GOLD_SOFT
  ctx.lineWidth = 3
  roundStroke(ctx, 52, 52, width - 104, height - 104, 22)

  const nameAr = (brand.restaurant_name || 'بلدي').split(' - ')[0]
  const nameEn = (brand.restaurant_name_en || 'Baladi').split(' - ')[0]
  const tagline = brand.tagline || 'طعم بلدي .. بمذاق ما بتنساه'

  const center = (text, y, size, color, bold = false, latin = false) => {
    ctx.fillStyle = color
    ctx.font = `${bold ? '700' : '400'} ${size}px ${latin ? 'Arial, sans-serif' : 'NotoNaskhBold, NotoNaskh, Cairo, sans-serif'}`
    ctx.textAlign = 'center'
    ctx.direction = latin ? 'ltr' : 'rtl'
    ctx.fillText(text, width / 2, y)
  }

  // try logo
  let drewLogo = false
  try {
    const logoUrl = brand.logo_url || '/brand-logo.svg'
    const logo = await loadImage(logoUrl)
    const logoSize = 168
    ctx.drawImage(logo, (width - logoSize) / 2, 88, logoSize, logoSize)
    drewLogo = true
  } catch {
    drewLogo = false
  }

  const titleY = drewLogo ? 300 : 150
  if (!drewLogo) {
    center(nameAr, titleY, 88, INK, true)
    center(nameEn.toUpperCase(), titleY + 58, 30, GOLD, true, true)
  } else {
    center(nameEn.toUpperCase(), titleY, 28, GOLD, true, true)
  }

  center(tagline, drewLogo ? 345 : 250, 32, OLIVE, false)
  center('امسح الرمز لفتح المنيو', drewLogo ? 410 : 320, 42, INK, true)
  center('SCAN TO VIEW THE MENU', drewLogo ? 460 : 370, 24, SOFT, true, true)

  // QR panel on cream card with gold ring
  const panel = 760
  const panelX = (width - panel) / 2
  const panelY = drewLogo ? 500 : 430
  roundRect(ctx, panelX - 10, panelY - 10, panel + 20, panel + 20, 40, GOLD, false)
  roundRect(ctx, panelX, panelY, panel, panel, 34, '#fffaf0', false)
  roundStrokeColor(ctx, panelX + 14, panelY + 14, panel - 28, panel - 28, 28, OLIVE, 3)

  const qrImg = await loadImage(qrDataUrl)
  const qrSize = 640
  const qx = panelX + (panel - qrSize) / 2
  const qy = panelY + (panel - qrSize) / 2
  ctx.drawImage(qrImg, qx, qy, qrSize, qrSize)

  // olive accents under QR
  ctx.strokeStyle = OLIVE
  ctx.lineWidth = 2
  ctx.beginPath()
  ctx.moveTo(width / 2 - 120, panelY + panel + 48)
  ctx.lineTo(width / 2 + 120, panelY + panel + 48)
  ctx.stroke()

  center('فطور بلدي • برجر • بيتزا • فلافل', panelY + panel + 100, 32, OLIVE, true)
  center('بدون تطبيق — افتح وتصفح فوراً', panelY + panel + 150, 28, SOFT, false)
  if (brand.phone) center(String(brand.phone), panelY + panel + 220, 36, INK, true, true)
  const address = (brand.address || 'إربد، شارع البتراء').split(',')[0]
  center(address.replace(/\//g, '،'), panelY + panel + 275, 28, SOFT, false)
  center('أهلًا وسهلًا فيكم', height - 90, 34, GOLD, true)

  const blob = await new Promise((resolve) => canvas.toBlob(resolve, 'image/png'))
  return blob
}

export async function generateMenuPdfBlob() {
  const cardBlob = await generateMenuCardPngBlob()
  const cardUrl = URL.createObjectURL(cardBlob)
  const img = await loadImage(cardUrl)

  const pdf = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4' })
  const cardW = 105
  const cardH = 148
  const gap = 8
  const pageW = 210
  const pageH = 297
  const startX = (pageW - 2 * cardW - gap) / 2
  const positions = [
    [startX, 15],
    [startX + cardW + gap, 15],
    [startX, pageH - 15 - cardH],
    [startX + cardW + gap, pageH - 15 - cardH],
  ]

  positions.forEach(([x, y]) => {
    pdf.addImage(img, 'PNG', x, y, cardW, cardH)
    pdf.setDrawColor(180)
    pdf.setLineDashPattern([2, 2], 0)
    pdf.rect(x, y, cardW, cardH)
  })

  URL.revokeObjectURL(cardUrl)
  return pdf.output('blob')
}

export function downloadBlob(blob, filename) {
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  a.click()
  URL.revokeObjectURL(url)
}

function loadImage(src) {
  return new Promise((resolve, reject) => {
    const img = new Image()
    img.crossOrigin = 'anonymous'
    img.onload = () => resolve(img)
    img.onerror = reject
    img.src = src
  })
}

function roundRect(ctx, x, y, w, h, r, color) {
  ctx.beginPath()
  ctx.moveTo(x + r, y)
  ctx.arcTo(x + w, y, x + w, y + h, r)
  ctx.arcTo(x + w, y + h, x, y + h, r)
  ctx.arcTo(x, y + h, x, y, r)
  ctx.arcTo(x, y, x + w, y, r)
  ctx.closePath()
  ctx.fillStyle = color
  ctx.fill()
}

function roundStroke(ctx, x, y, w, h, r) {
  ctx.beginPath()
  ctx.moveTo(x + r, y)
  ctx.arcTo(x + w, y, x + w, y + h, r)
  ctx.arcTo(x + w, y + h, x, y + h, r)
  ctx.arcTo(x, y + h, x, y, r)
  ctx.arcTo(x, y, x + w, y, r)
  ctx.closePath()
  ctx.stroke()
}

function roundStrokeColor(ctx, x, y, w, h, r, color, lineWidth) {
  ctx.strokeStyle = color
  ctx.lineWidth = lineWidth
  roundStroke(ctx, x, y, w, h, r)
}
