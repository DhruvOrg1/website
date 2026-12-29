using System.Data.SqlClient;

namespace DemoStore.Payments
{
    public class PaymentService
    {
        private const string ConnectionString =
            "Server=localhost;Database=payments;User Id=sa;Password=Admin@123;";

        public object GetPayment(string paymentId)
        {
            var connection = new SqlConnection(ConnectionString);
            connection.Open();
            var command = new SqlCommand(
                "SELECT * FROM Payments WHERE Id = '" + paymentId + "'", connection);
            return command.ExecuteScalar();
        }
    }
}
