// The first visit's guide (#64), on the issue pages: three steps over the rail (its ticks, the
// archive, the sources), each lit through a hole in a veil the colour of the page, with a card
// beside it. It shows once, after the rail's entrance, and never again once it is finished or
// skipped (localStorage "guide-seen", shared by both languages). The ⓘ toolbar's button plays it
// again. Inlined after press.js, which has by then started the entrance.
;(() => {
  const KEY = "guide-seen"
  const root = $("#guide")
  if (!root) return
  const hole = $("#guideHole")
  const card = $("#guideCard")
  const rail = $("#rail")
  const steps = JSON.parse(root.dataset.steps)
  const phone = matchMedia("(max-width: 899px)")
  const targets = [$("#ticks"), ...rail.querySelectorAll(".icon-btn .ic")]
  const PAD = 6
  let step = -1
  let opener = null

  function $(s) {
    return document.querySelector(s)
  }

  function render() {
    const s = steps[step]
    $("#guideN").textContent = `${step + 1} / ${steps.length}`
    $("#guideTitle").textContent = s.title
    $("#guideText").textContent = phone.matches && s.touch ? s.touch : s.text
    $("#guideNext").textContent = step === steps.length - 1 ? root.dataset.done : root.dataset.next
    // the card comes in again on each step
    card.classList.remove("in")
    void card.offsetWidth
    card.classList.add("in")
    place()
  }

  // The hole over this step's target, and the card to its right (on a phone the card sits at the
  // bottom of the screen, in the stylesheet).
  function place() {
    if (step < 0) return
    // a lit icon shows at full strength, as on hover
    targets.forEach((t, i) => t.classList.toggle("guide-lit", i === step))
    const r = targets[step].getBoundingClientRect()
    Object.assign(hole.style, {
      left: r.left - PAD + "px",
      top: r.top - PAD + "px",
      width: r.width + PAD * 2 + "px",
      height: r.height + PAD * 2 + "px",
    })
    if (phone.matches) {
      card.style.left = card.style.top = ""
      return
    }
    const h = card.offsetHeight
    card.style.left = r.right + PAD + 16 + "px"
    card.style.top = Math.max(16, Math.min(innerHeight - h - 16, r.top + r.height / 2 - h / 2)) + "px"
  }

  function open() {
    if (step >= 0) return
    opener = document.activeElement
    step = 0
    root.hidden = false
    // the first hole appears where it is, without sliding in from the corner
    root.classList.add("still")
    render()
    requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove("still")))
    $("#guideNext").focus()
  }

  function close() {
    step = -1
    targets.forEach((t) => t.classList.remove("guide-lit"))
    root.hidden = true
    try {
      localStorage.setItem(KEY, "1")
    } catch {}
    if (opener && opener !== document.body) opener.focus()
  }

  $("#guideNext").addEventListener("click", () => {
    if (step === steps.length - 1) close()
    else {
      step++
      render()
    }
  })
  $("#guideSkip").addEventListener("click", close)
  root.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      e.stopPropagation()
      close()
    } else if (e.key === "Tab") {
      // keep the focus on the card's two buttons: either way, Tab goes to the other one
      e.preventDefault()
      ;($("#guideSkip") === document.activeElement ? $("#guideNext") : $("#guideSkip")).focus()
    }
  })
  addEventListener("resize", place)
  phone.addEventListener("change", () => step >= 0 && render())

  // from the ⓘ toolbar: close it, then play the guide
  const replay = $("#guideBtn")
  if (replay)
    replay.addEventListener("click", (e) => {
      e.stopPropagation()
      $("#tools").classList.remove("open")
      $("#info").setAttribute("aria-expanded", "false")
      open()
      opener = $("#info")
    })

  // First visit: wait for the rail's entrance (press.js marks a page without one .still), so the
  // ticks and icons are all there. Not for crawlers, nor when the choice cannot be remembered.
  let seen = true
  try {
    seen = localStorage.getItem(KEY) === "1"
  } catch {}
  if (seen || /bot|crawl|spider|slurp/i.test(navigator.userAgent)) return
  const ticks = rail.querySelectorAll(".tick").length
  const W = Math.min(20, ticks)
  const entrance = rail.classList.contains("still") ? 0 : (W + targets.length) * 0.1 + 0.4
  setTimeout(open, (entrance + 0.6) * 1000)
})()
