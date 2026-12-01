(sde:clear)

(define H 37.677)
(define Rcu 2.27681)
(define Tox 0.29933)
(define Rox (+ Rcu Tox))
(define Rsub 15.0)
(define NA 1.4e15)

(sdegeo:set-default-boolean "ABA")

(sdegeo:create-rectangle
  (position 0 Rcu 0)
  (position H Rox 0)
  "Oxide" "R.Oxide")

(sdegeo:create-rectangle
  (position 0 Rox 0)
  (position H Rsub 0)
  "Silicon" "R.Silicon")

(sdegeo:define-contact-set
  "tsv" 4 (color:rgb 1 0 0) "##")

(sdegeo:set-contact
  (find-edge-id (position (/ H 2) Rcu 0))
  "tsv")

(sdegeo:define-contact-set
  "substrate" 4 (color:rgb 0 0 1) "##")

(sdegeo:set-contact
  (find-edge-id (position (/ H 2) Rsub 0))
  "substrate")

(sdedr:define-constant-profile
  "Doping.Si"
  "BoronActiveConcentration"
  NA)

(sdedr:define-constant-profile-region
  "Placement.Doping"
  "Doping.Si"
  "R.Silicon")

(sdedr:define-refeval-window
  "Window.Global" "Rectangle"
  (position 0 Rcu 0)
  (position H Rsub 0))

(sdedr:define-refinement-size
  "Ref.Global"
  1.0 0.5
  0.05 0.02)

(sdedr:define-refinement-placement
  "Place.Global"
  "Ref.Global"
  "Window.Global")

(sdedr:define-refeval-window
  "Window.Interface" "Rectangle"
  (position 0 Rcu 0)
  (position H (+ Rox 2.0) 0))

(sdedr:define-refinement-size
  "Ref.Interface"
  0.5 0.05
  0.05 0.005)

(sdedr:define-refinement-placement
  "Place.Interface"
  "Ref.Interface"
  "Window.Interface")

(sdedr:define-refinement-function
  "Ref.Global"
  "MaxLenInt"
  "Silicon" "Oxide"
  0.01 1.5 "DoubleSide")

(sde:build-mesh "" "tsv_single")
