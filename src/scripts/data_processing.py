from src.utils.data_processing import transform_pdfs_to_csv, juntar_csvs


if __name__ == "__main__":
    # 1) PDF de raw -> CSV en clean
    transform_pdfs_to_csv()
    # 2) todos los CSV -> una tabla con plazo
    juntar_csvs()
