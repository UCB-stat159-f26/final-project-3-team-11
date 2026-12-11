ENV_NAME = stat159-final-project

ANALYSIS_NOTEBOOKS = 01_data_preparation.ipynb \
                    02_temporal_patterns.ipynb \
                    03_statistical_analysis.ipynb \
                    main.ipynb

NOTEBOOKS = $(ANALYSIS_NOTEBOOKS) $(filter-out $(ANALYSIS_NOTEBOOKS),$(wildcard *.ipynb))

.PHONY: all env

all:
	set -e; \
	for notebook in $(NOTEBOOKS); do \
		conda run -n $(ENV_NAME) jupyter nbconvert \
			--to notebook \
			--execute \
			--inplace \
			--ExecutePreprocessor.kernel_name=$(ENV_NAME) \
			--ExecutePreprocessor.timeout=600 \
			"$$notebook"; \
	done

env:
	if conda env list | awk '{print $$1}' | grep -Fxq "$(ENV_NAME)"; then \
		conda env update -n $(ENV_NAME) -f environment.yml; \
	else \
		conda env create -f environment.yml; \
	fi
	conda run -n $(ENV_NAME) python -m ipykernel install \
		--sys-prefix --name $(ENV_NAME)