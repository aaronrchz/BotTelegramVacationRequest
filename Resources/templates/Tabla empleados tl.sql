USE [GLSYS_WatchDog]
GO

/****** Object:  Table [dbo].[GLSYS_Empleados_telegram]    Script Date: 26/10/2022 03:08:28 p. m. ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[GLSYS_Empleados_telegram](
	[id_empleado] [int] NOT NULL,
	[Nombres] [nvarchar](50) NOT NULL,
	[ApellidoP] [nvarchar](50) NOT NULL,
	[ApellidoM] [nvarchar](50) NOT NULL,
	[Departamento] [int] NOT NULL,
	[Telegram_chat_id] [nvarchar](50) NULL,
	[Telegram_user_id] [nvarchar](50) NULL,
	[Telefono] [nvarchar](50) NOT NULL,
	[Activo] [bit] NOT NULL,
	[Encargado] [int] NOT NULL,
 CONSTRAINT [PK_GLSYS_Empleados_telegram] PRIMARY KEY CLUSTERED 
(
	[id_empleado] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO

