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
		MaxElementSize = ( 1 0.5 )
		MinElementSize = ( 0.05 0.02 )
		RefineFunction = MaxLenInt(Interface("Silicon","Oxide"), Value=0.01, factor=1.5, DoubleSide)
	}
	Refinement "Ref.Interface" {
		MaxElementSize = ( 0.5 0.05 )
		MinElementSize = ( 0.05 0.005 )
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
		RefineWindow = Rectangle [(0 2.27681) (37.677 15)]
	}
	Refinement "Place.Interface" {
		Reference = "Ref.Interface"
		RefineWindow = Rectangle [(0 2.27681) (37.677 4.57614)]
	}
}

