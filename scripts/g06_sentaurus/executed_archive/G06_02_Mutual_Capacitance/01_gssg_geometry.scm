(sde:clear)

; G06.2 - GSSG planar cross-section
; All geometric dimensions in um

(define D 4.55362)
(define P 15.14774)
(define H 37.677)
(define Tox 0.29933)
(define Rcu (/ D 2.0))
(define Rox (+ Rcu Tox))
(define NA 1.4e15)

(define Margin 15.0)

(define Xmin (- (* -1.5 P) Margin))
(define Xmax (+ (* 1.5 P) Margin))
(define Ymin (- Margin))
(define Ymax Margin)

(sdegeo:set-default-boolean "ABA")

; Silicon substrate

(sdegeo:create-rectangle
  (position Xmin Ymin 0)
  (position Xmax Ymax 0)
  "Silicon" "R.Silicon")

; Reusable TSV construction function

(define (make-tsv x name)

  (sdegeo:create-circle
    (position x 0 0)
    Rox
    "Oxide"
    (string-append "R.Oxide." name))

  (let ((metal
    (sdegeo:create-circle
      (position x 0 0)
      Rcu
      "Metal"
      (string-append "R.Metal." name))))

    (sdegeo:define-contact-set
      name 4 (color:rgb 1 0 0) "##")

    (sdegeo:set-contact metal name "remove")
  )
)

; GSSG arrangement

(make-tsv (* -1.5 P) "G1")
(make-tsv (* -0.5 P) "A")
(make-tsv (*  0.5 P) "B")
(make-tsv (*  1.5 P) "G2")

; Grounded outer substrate contact

(sdegeo:define-contact-set
  "substrate" 4 (color:rgb 0 0 1) "##")

(sdegeo:set-contact
  (find-edge-id (position 0 Ymin 0))
  "substrate")

(sdegeo:set-contact
  (find-edge-id (position 0 Ymax 0))
  "substrate")

(sdegeo:set-contact
  (find-edge-id (position Xmin 0 0))
  "substrate")

(sdegeo:set-contact
  (find-edge-id (position Xmax 0 0))
  "substrate")

; Silicon doping

(sdedr:define-constant-profile
  "Doping.Si"
  "BoronActiveConcentration"
  NA)

(sdedr:define-constant-profile-region
  "Placement.Doping"
  "Doping.Si"
  "R.Silicon")

; Global mesh

(sdedr:define-refeval-window
  "Window.Global" "Rectangle"
  (position Xmin Ymin 0)
  (position Xmax Ymax 0))

(sdedr:define-refinement-size
  "Ref.Global"
  1.0 1.0
  0.02 0.02)

(sdedr:define-refinement-placement
  "Place.Global"
  "Ref.Global"
  "Window.Global")

; Interface refinement

(sdedr:define-refinement-function
  "Ref.Global"
  "MaxLenInt"
  "Silicon" "Oxide"
  0.02 1.5 "DoubleSide")

; Save geometry and mesh

(sde:save-model "gssg")
(sde:build-mesh "" "gssg")
