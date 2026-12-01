Title "Untitled"

Controls {
}

IOControls {
	EnableSections
}

Definitions {
	Constant "Doping.Si" {
		Species = "BoronActiveConcentration"
		Value = 1.4e+15
	}
	Refinement "Ref.Global" {
		MaxElementSize = ( 1 1 )
		MinElementSize = ( 0.02 0.02 )
		RefineFunction = MaxLenInt(Interface("Silicon","Oxide"), Value=0.02, factor=1.5, DoubleSide)
	}
}

Placements {
	Constant "Placement.Doping" {
		Reference = "Doping.Si"
		EvaluateWindow {
			Element = region ["R.Silicon"]
		}
	}
	Refinement "Place.Global" {
		Reference = "Ref.Global"
		RefineWindow = Rectangle [(-37.72161 -15) (37.72161 15)]
	}
}

