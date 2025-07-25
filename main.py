from src.cnnClassifier.utils.common import logger
from src.cnnClassifier.pipeline.stage_01_data_ingestion import DataIngestionPipeline
from src.cnnClassifier.pipeline.stage_02_prepare_base_model import PrepareBaseModelPipeline
from src.cnnClassifier.pipeline.stage_03_model_training import ModelTrainingPipeline


STAGE_NAME = "Main Training Pipeline"


def main():
    """
    Main function to run the complete training pipeline.
    """
    try:
        logger.info(f"Starting {STAGE_NAME}...")
        
        # Stage 1: Data Ingestion
        logger.info("=" * 50)
        logger.info("Starting Stage 1: Data Ingestion")
        logger.info("=" * 50)
        data_ingestion = DataIngestionPipeline()
        data_ingestion.main()
        
        # Stage 2: Prepare Base Model
        logger.info("=" * 50)
        logger.info("Starting Stage 2: Prepare Base Model")
        logger.info("=" * 50)
        prepare_base_model = PrepareBaseModelPipeline()
        prepare_base_model.main()
        
        # Stage 3: Model Training
        logger.info("=" * 50)
        logger.info("Starting Stage 3: Model Training")
        logger.info("=" * 50)
        model_training = ModelTrainingPipeline()
        model_training.main()
        
        logger.info(f"{STAGE_NAME} completed successfully")
        
    except Exception as e:
        logger.error(f"Error in {STAGE_NAME}: {e}")
        raise


if __name__ == "__main__":
    try:
        logger.info(f">>>>>> {STAGE_NAME} started <<<<<<")
        main()
        logger.info(f">>>>>> {STAGE_NAME} completed <<<<<<")
    except Exception as e:
        logger.error(f"Error in {STAGE_NAME}: {e}")
        raise
